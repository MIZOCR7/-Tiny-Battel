import pygame
from settings import WIDTH, HEIGHT 

SCENE = [
  (0, 0, 0.6), (1, 0, 0.2), (2, 0, 0.2), (3, 0, 0.2), (4, 0, 0.3), (5, 0, 0.3),  
  (6, 1, 0.3), (5, 2, 0.3), (6, 3, 0.3), (5, 4, 0.3), (6, 5, 0.8),              
  (7, 6, 0.4), (7, 7, 0.4), (8, 8, 0.8),                                        
  (9, 9, 1.0),                                                                 
]

def load_frames(path, flip=False):
  sheet = pygame.image.load(path).convert_alpha()
  cell = sheet.get_width() // 10
  frames = []
  for i in range(10):
    frame = sheet.subsurface((i * cell + 50, 50, 55, 52))
    frame = pygame.transform.scale(frame, (55 * 5, 52 * 5)) 
    frames.append(pygame.transform.flip(frame, flip, False)) 
  return frames 

class proposal:
  def __init__(self):
    self.him = load_frames('assets/characters/Proposal/proposal.png') 
    self.her = load_frames('assets/characters/Proposal/accept.png', flip=True) 
    self.step = 0
    self.timer = 0 
    
  def draw(self, screen, font):
    shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    shade.fill((20, 10, 30, 235))
    screen.blit(shade, (0,0)) 
    
    his_frame, her_frame, _ = SCENE[self.step]
    top = HEIGHT // 2 - 130
    screen.blit(self.him[his_frame], (WIDTH // 2 - 270, top))
    screen.blit(self.her[her_frame], (WIDTH // 2 - 60, top)) 
    
    done = self.step == len(SCENE) - 1
    message = 'She said Yes!' if done else 'Will you marry me?'
    text = font.render(message, True, (255, 150, 190))
    screen.blit(text, text.get_rect(center=(WIDTH // 2, top-40)))
    if done:
      hint = font.render('You Win!  Press R to restart', True, (255, 255, 0))
      screen.blit(hint, hint.get_rect(center=(WIDTH // 2, top + 320))) 
  
  def update(self, dt):
    self.timer += dt
    if self.step < len(SCENE) - 1 and self.timer >= SCENE[self.step][2]:
      self.timer = 0
      self.step += 1
