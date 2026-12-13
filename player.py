import pygame
from entities import AnimatedSprites
from settings import WIDTH, HEIGHT 



class Player(AnimatedSprites):
  def __init__(self, pos, frames, groups, monsters_group, animation_speed=10):
    super().__init__(pos, frames, groups, animation_speed) 
    self.set_state('Idle')
    
    self.monsters_group = monsters_group
    
    self.pos = pygame.math.Vector2(self.rect.midbottom) 
    self.speed = 260
    self.direction = 0
    self.y_vel = 0
    self.gravity = 1200
    self.jump_force = -550
    self.on_ground = False
    self.floor_y = 700 
    
    self.hitbox = self.image.get_rect(midbottom=self.rect.midbottom)
          
          
  def input(self):
    keys = pygame.key.get_pressed()
    self.direction = 0

    if keys[pygame.K_d]:
      self.direction = 1
      self.facing_right = True
      self.set_state('Run')
    elif keys[pygame.K_a]:
      self.direction = -1
      self.facing_right = False
      self.set_state('Run')
    elif keys[pygame.K_x]:
      self.set_state('Attack')
    else:
      self.set_state('Idle') 
    
    if not self.on_ground: self.set_state('Jump')

    if keys[pygame.K_SPACE] and self.on_ground:
      self.y_vel = self.jump_force
      self.on_ground = False
      
  
  def apply_physics(self, dt):
    self.pos.x += self.direction * self.speed * dt
    self.rect.midbottom = (round(self.pos.x), round(self.pos.y))
    self.hitbox.midbottom = self.rect.midbottom
    
    for monster in self.monsters_group:
      if self.hitbox.colliderect(monster.hitbox):
        if self.direction > 0:
          self.hitbox.right = monster.hitbox.left
        elif self.direction < 0:
          self.hitbox.left = monster.hitbox.right 
        self.rect.midbottom = self.hitbox.midbottom
        self.pos.x = self.rect.midbottom[0] 

    self.pos.x = max(0, min(WIDTH, self.pos.x))
    self.rect.midbottom = (round(self.pos.x), round(self.pos.y))
    self.hitbox.midbottom = self.rect.midbottom

    self.on_ground = False
    self.y_vel += self.gravity * dt
    self.pos.y += self.y_vel * dt

    if self.pos.y >= self.floor_y:
      self.pos.y = self.floor_y
      self.y_vel = 0
      self.on_ground = True

    self.rect.midbottom = (round(self.pos.x), round(self.pos.y))
    self.hitbox.midbottom = self.rect.midbottom

    for monster in self.monsters_group:
      if self.hitbox.colliderect(monster.hitbox):
        if self.y_vel > 0:
          self.hitbox.bottom = monster.hitbox.top
          self.y_vel = 0
          self.on_ground = True
        elif self.y_vel < 0:
          self.hitbox.top = monster.hitbox.bottom
          self.y_vel = 0
        self.rect.midbottom = self.hitbox.midbottom
        self.pos.y = self.rect.midbottom[1]

    
  
  def update(self, dt):
    self.input() 
    self.apply_physics(dt) 
    super().update(dt) 
    
    
    
    
    
    
    
    
