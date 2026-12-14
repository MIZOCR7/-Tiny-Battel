import pygame 


class AnimatedSprites(pygame.sprite.Sprite):
  def __init__(self, pos, sheets, groups, animation_speed=10):
    super().__init__(groups) 
    
    if isinstance(sheets, dict):
      self.animations = {
        state: self.slice_sheet(sheet) for state, sheet in sheets.items() 
      } 
      self.state = list(sheets.keys())[0] 
    else:
      self.animations = {"default": self.slice_sheet(sheets)} 
      self.state = 'default' 
    
    self.animation_speed = animation_speed
    self.loop = True 
    self.animation_finished = False 
    self.frame_index = 0 
    self.facing_right = True 
    self.image = self.animations[self.state][0]
    self.rect = self.image.get_rect(midbottom=pos)
  
  
  def slice_sheet(self, sheet, scale=2):
    mask = pygame.mask.from_surface(sheet)
    rects = mask.get_bounding_rects()
    rects.sort(key=lambda r: (r.y // 32, r.x))
    frames = []
    for rect in rects:
      frame = sheet.subsurface(rect)
      if scale != 1:
        frame = pygame.transform.scale(frame, (rect.width * scale, rect.height * scale))
      frames.append(frame)
    return frames
 
  
  
  def set_state(self, new_state, loop=True):
    if new_state != self.state and new_state in self.animations:
      self.state = new_state
      self.frame_index = 0 
      self.loop = loop
      self.animation_finished = False 
  
  
  def animate(self, dt):
    current_frames = self.animations[self.state]

    self.frame_index += self.animation_speed * dt
    if self.frame_index >= len(current_frames):
      if self.loop:
        self.frame_index = 0 
      else:
        self.frame_index = len(current_frames) - 0.01 
        self.animation_finished = True 

    frame = current_frames[int(self.frame_index)]

    if not self.facing_right:
      frame = pygame.transform.flip(frame, True, False)

    self.image = frame
    self.rect = self.image.get_rect(midbottom=self.rect.midbottom)

  
  def update(self, dt):
    self.animate(dt) 
