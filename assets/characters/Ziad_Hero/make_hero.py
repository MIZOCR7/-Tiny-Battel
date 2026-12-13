from PIL import Image, ImageDraw
from math import sin, cos, radians
import zipfile
W=150; GROUND=100; CX=72
def C(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
OUT=C('140f14')
PAL={'O':OUT,'H':C('231815'),'h':C('46302a'),'S':C('d99a70'),'s':C('b3734f'),'L':C('ecb489'),
     'B':C('2a1a14'),'W':C('f6efe8'),'E':C('3a1f14'),'M':C('7e3830'),'T':C('fff8ee'),'m':C('a8704f')}
HEAD="""
.....OOOOOOOO.....
...OOHHhhhhHHOO...
..OHHhhhhHHHHHHO..
.OHHHHHHHHHHHHHHO.
.OHHHHHHHHHHHHHHO.
.OHHHHHHSSHHSSHHO.
.OHHHHSSLLLLLLSHO.
.OHHHSBBBBSSBBBSO.
OSSHsSSWESSSSWESO.
OSsSsSSWESSSSWESO.
.OSSsSSSSSSSsLSSO.
..OOsSSSSSSSssSO..
...OsSSSSSSSSSO...
...OsSSMSSSSMSO...
....OsSSMTTMSO....
.....OsSSSSSO.....
......OOOOOO......
""".split()
def head(face):
    im=Image.new('RGBA',(18,len(HEAD)))
    for y,row in enumerate(HEAD):
        for x,ch in enumerate(row):
            if face!='open' and ch in 'WE': ch='B'
            if face=='pain' and y==14 and ch=='T': ch='M'
            if ch!='.': im.putpixel((x,y),PAL[ch])
    return im
def layer(): 
    im=Image.new('RGBA',(W,W)); return im,ImageDraw.Draw(im)
def outline(im):
    a=im.load(); o=im.copy(); p=o.load()
    for y in range(1,W-1):
        for x in range(1,W-1):
            if not a[x,y][3] and any(a[x+i,y+j][3] for i,j in ((1,0),(-1,0),(0,1),(0,-1))): p[x,y]=OUT
    return o
def pt(p,a,l): return (p[0]+l*sin(radians(a)), p[1]+l*cos(radians(a)))
def R(p): return (round(p[0]),round(p[1]))
def limb(d,a,b,w,col):
    d.line([R(a),R(b)],fill=col,width=w)
    r=(w-1)//2
    for q in (R(a),R(b)): d.ellipse([q[0]-r,q[1]-r,q[0]+r,q[1]+r],fill=col)
def leg(hip,ang,back):
    im,d=layer(); knee=pt(hip,ang[0],8); foot=pt(knee,ang[1],8)
    col=C('27324f') if back else C('384a74')
    limb(d,hip,knee,5,col); limb(d,knee,foot,4,col)
    x,y=R(foot); d.rectangle([x-2,y-1,x+3,y+2],fill=C('3b2620') if back else C('5a3a2c'))
    d.line([x-2,y+2,x+3,y+2],fill=C('d8cfc4'))
    return outline(im)
def arm(sh,ang,back):
    im,d=layer(); el=pt(sh,ang[0],7); hand=pt(el,ang[1],7)
    col=C('23232d') if back else C('3c3c4e')
    limb(d,sh,el,4,col); limb(d,el,hand,3,col)
    x,y=R(hand); d.rectangle([x-1,y-1,x+1,y+1],fill=PAL['s'] if back else PAL['S'])
    return outline(im),hand
def sword(hand,ang):
    im,d=layer(); g=pt(hand,ang,3); tip=pt(g,ang,19); n=ang+90
    d.line([R(pt(hand,ang,-3)),R(g)],fill=C('6b3f26'),width=2)
    d.line([R(g),R(tip)],fill=C('b9c6d6'),width=3)
    d.line([R(g),R(pt(g,ang,17))],fill=C('f4f9ff'),width=1)
    d.line([R(pt(g,n,4)),R(pt(g,n,-4))],fill=C('e8b23a'),width=2)
    return outline(im)
def torso(hip,neck):
    im,d=layer(); hx,hy=R(hip); nx,ny=R(neck)
    d.polygon([(nx-5,ny),(nx+4,ny),(hx+4,hy),(hx-4,hy)],fill=C('30303e'))
    d.line([(nx-5,ny+1),(hx-4,hy-1)],fill=C('22222c'),width=2)
    d.line([(nx+3,ny+2),(hx+3,hy-2)],fill=C('49495e'))
    d.polygon([(nx-2,ny),(nx+1,ny+3),(nx+3,ny)],fill=PAL['s'])          # open collar
    d.line([(nx-3,ny),(nx+1,ny+4),(nx+4,ny)],fill=C('5b5b72'))
    for t in (0.45,0.65,0.85):                                           # white buttons
        d.point((round(nx+1+(hx+1-nx-1)*t),round(ny+(hy-ny)*t)),fill=C('eeeeee'))
    d.line([(hx-4,hy),(hx+4,hy)],fill=C('6b4a2e'))
    return outline(im)
def pose(**k):
    p=dict(lean=1,crouch=0,lf=(12,0),lb=(-14,-6),af=(20,75),ab=(-20,10),sw=125,face='open',hd=0,dx=0,lift=0,arc=None,blade=True)
    p.update(k); return p
def render(p):
    probe=[pt(pt((0,0),a[0],8),a[1],8)[1] for a in (p['lf'],p['lb'])]
    hip=(CX+p['dx'], GROUND-2-max(probe)-p['lift'])
    neck=(hip[0]+p['lean'], hip[1]-13+p['crouch'])
    sh=(neck[0]-1,neck[1]+3)
    c=Image.new('RGBA',(W,W))
    ab,_=arm((sh[0]-3,sh[1]),p['ab'],True); af,hand=arm((sh[0]+2,sh[1]),p['af'],False)
    for l in (ab,leg((hip[0]-2,hip[1]),p['lb'],True),leg((hip[0]+2,hip[1]),p['lf'],False),torso(hip,neck)):
        c.alpha_composite(l)
    c.alpha_composite(head(p['face']),(round(neck[0])-8+p['hd'],round(neck[1])-15))
    if p['arc']:                                                          # sword trail
        a0,a1,al=p['arc']; fx,d=layer(); o=R(hand)
        def ang(a): return 90-a
        box=[o[0]-23,o[1]-23,o[0]+23,o[1]+23]
        d.pieslice(box,ang(a1),ang(a0),fill=(170,215,255,al))
        d.pieslice([o[0]-15,o[1]-15,o[0]+15,o[1]+15],ang(a1)-2,ang(a0)+2,fill=(0,0,0,0))
        d.arc(box,ang(a1),ang(a0),fill=(255,255,255,min(255,al+60)),width=2)
        c.alpha_composite(fx)
    if p['blade']: c.alpha_composite(sword(hand,p['sw']))
    c.alpha_composite(af)
    return c
P=pose
def run(i):
    cyc=[(42,20),(20,-8),(-2,-28),(-28,-55),(-36,-95),(-5,-100),(30,-45),(50,5)]
    f,b=cyc[i],cyc[(i+4)%8]; s=sin(radians(i*45))
    return P(lean=3,lf=f,lb=b,lift=[0,0,1,3,0,0,1,3][i],af=(-10*s+5,60-20*s),ab=(40*s,40*s+55),sw=115-12*s)
idle=[P(crouch=c,af=(20,75+a),sw=125+a,face=f) for c,a,f in
      [(0,0,'open'),(0,0,'open'),(1,2,'open'),(1,4,'open'),(1,4,'open'),(1,2,'shut'),(0,0,'open'),(0,0,'open')]]
attack=[P(lean=0,af=(-30,40),sw=150),
        P(lean=-2,af=(-100,-150),sw=-140,ab=(30,80),lf=(20,5),face='open'),
        P(lean=-2,af=(-140,-175),sw=-120,ab=(40,90),lf=(24,6),lb=(-20,-10)),
        P(lean=4,af=(80,95),sw=100,arc=(100,215,170),lf=(40,8),lb=(-35,-22),ab=(-50,-20),dx=3),
        P(lean=5,af=(45,55),sw=45,arc=(45,170,200),lf=(45,8),lb=(-40,-28),ab=(-60,-30),dx=4),
        P(lean=4,af=(30,40),sw=30,arc=(30,100,90),lf=(40,6),lb=(-36,-24),ab=(-45,-15),dx=4),
        P(lean=2,af=(25,60),sw=80,lf=(25,2),lb=(-22,-12),dx=2),
        P()]
jump=[P(crouch=3,lf=(55,-30),lb=(25,-60),ab=(-45,-20),af=(-10,50),lean=3),
      P(lift=2,lf=(5,-2),lb=(-22,-30),ab=(120,150),af=(40,110),sw=150),
      P(lift=8,lf=(45,-25),lb=(-10,-60),ab=(130,160),af=(45,115),sw=150),
      P(lift=11,lf=(70,-20),lb=(30,-80),ab=(100,130),af=(45,100),sw=130),
      P(lift=11,lf=(65,-10),lb=(15,-75),ab=(80,110),af=(35,90),sw=120),
      P(lift=8,lf=(35,0),lb=(-20,-50),ab=(110,140),af=(55,100),sw=110),
      P(lift=3,lf=(20,-2),lb=(-20,-30),ab=(100,125),af=(50,95),sw=105),
      P(crouch=3,lf=(50,-35),lb=(10,-55),ab=(40,80),af=(30,70),lean=3,sw=100)]
hit=[P(lean=-4,dx=-3,face='pain',hd=-1,af=(50,120),ab=(-70,-40),lf=(28,8),lb=(-8,-8),sw=150),
     P(lean=-5,dx=-5,crouch=2,face='pain',hd=-2,af=(60,130),ab=(-90,-60),lf=(35,12),lb=(-5,-25),sw=160),
     P(lean=-2,dx=-3,crouch=1,face='pain',af=(35,95),ab=(-40,-10),sw=135),
     P()]
def lying(bounce):
    body=render(P(lean=0,lf=(6,4),lb=(-8,-4),af=(12,20),ab=(-14,-8),face='shut',blade=False))
    body=body.crop(body.getbbox()).rotate(90,expand=True)
    c=Image.new('RGBA',(W,W))
    c.alpha_composite(body,(CX-30,GROUND+1-body.height-bounce))
    s=sword((CX+24,GROUND-2),90); c.alpha_composite(s)
    return c
death=[hit[0],hit[1],
       P(lean=-3,dx=-4,crouch=3,lf=(50,-50),lb=(10,-80),af=(15,30),ab=(-30,-10),sw=60,face='pain',hd=-1),
       P(lean=-6,dx=-5,crouch=4,lf=(80,-70),lb=(40,-95),af=(-10,10),ab=(-40,-20),sw=75,face='shut',hd=-2,blade=False)]
STATES={'Idle':(idle,130),'Run':([run(i) for i in range(8)],85),'Attack':(attack,80),
        'Jump':(jump,100),'Take Hit':(hit,110),'Death':(death,140)}
frames={}
for n,(ps,ms) in STATES.items():
    fr=[render(p) for p in ps]
    if n=='Death':
        s=sword((CX+24,GROUND-2),90); fr[3].alpha_composite(s); fr+=[lying(2),lying(0)]
    frames[n]=fr
d='/mnt/user-data/outputs/Ziad_Hero/'
for n,fr in frames.items():
    sh=Image.new('RGBA',(W*len(fr),W))
    for i,f in enumerate(fr): sh.paste(f,(i*W,0))
    sh.save(d+n+'.png')
with zipfile.ZipFile('/mnt/user-data/outputs/Ziad_Hero.zip','w') as z:
    for n in frames: z.write(d+n+'.png',n+'.png')
    z.write(__file__,'make_hero.py')
def view(f):
    bg=Image.new('RGBA',(100,70),(122,136,158,255)); bg.alpha_composite(f.crop((25,40,125,110))); return bg.resize((400,280),0)
# review sheet
rv=Image.new('RGBA',(3200,280*6),(60,60,70,255))
for r,(n,fr) in enumerate(frames.items()):
    for i,f in enumerate(fr): rv.paste(view(f),(i*400,r*280))
rv.resize((1600,840),0).save('/home/claude/h/review.png')
view(frames['Idle'][0]).resize((800,560),0).save('/home/claude/h/big.png')
# animated preview: all states side by side
names=list(frames); out=[]
t=0
while t<3360:
    c=Image.new('RGBA',(1200,600))
    for k,n in enumerate(names):
        fr,ms=frames[n],STATES[n][1]
        j=(t//ms)%(len(fr)+(4 if n=='Death' else 0)); f=fr[min(j,len(fr)-1)]
        c.paste(view(f),((k%3)*400,(k//3)*300)); ImageDraw.Draw(c).text(((k%3)*400+8,(k//3)*300+284),n,fill='white')
    out.append(c.convert('RGB')); t+=80
out[0].save('/mnt/user-data/outputs/Ziad_Hero_preview.gif',save_all=True,append_images=out[1:],duration=80,loop=0)
