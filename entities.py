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
    self.frame_index = 0 
    self.facing_right = True 
    self.image = self.animations[self.state][0]
    self.rect = self.image.get_rect(midbottom=pos)
  
  
  def slice_sheet(self, sheet):
    mask = pygame.mask.from_surface(sheet)
    rects = mask.get_bounding_rects()
    rects.sort(key=lambda r: (r.y // 32, r.x))
    return [sheet.subsurface(rect) for rect in rects] 
  
  
  def set_state(self, new_state):
    if new_state != self.state and new_state in self.animations:
      self.state = new_state
      self.frame_index = 0 
  
  def animate(self, dt):
    current_frames = self.animations[self.state]

    self.frame_index += self.animation_speed * dt
    if self.frame_index >= len(current_frames):
      self.frame_index = 0

    frame = current_frames[int(self.frame_index)]

    if not self.facing_right:
      frame = pygame.transform.flip(frame, True, False)

    self.image = frame
    self.rect = self.image.get_rect(midbottom=self.rect.midbottom)

  
  def update(self, dt):
    self.animate(dt) 
