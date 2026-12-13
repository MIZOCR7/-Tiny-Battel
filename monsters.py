import pygame
from entities import AnimatedSprites
from settings import MONSTERS_SPEEDS, MONSTERS_HEALTH, WIDTH, HEIGHT
from support import loading_monsters


class Monster(AnimatedSprites):
  def __init__(self, pos, monster_sheets, groups, monster_type='skeleton1', animation_speed=10): 
    super().__init__(pos, monster_sheets[monster_type], groups, animation_speed) 
    
    self.set_state('Run') 
    self.pos = pygame.math.Vector2(self.rect.midbottom) 
    self.monster_type = monster_type
    self.gravity = 750
    
    self.speed = MONSTERS_SPEEDS[monster_type] 
    
    self.direction = 1 
    self.on_ground = True
    self.y_vel = 10 
    self.floor_y = 700 
    self.on_ground = True 
  
  def skeletons_movement(self, dt):
    pass 
    
  
  def move(self, dt):
    self.pos.x += self.direction * self.speed * dt + 0.5
    self.rect.midbottom = (round(self.pos.x), round(self.pos.y))   
    
      
    self.y_vel += self.gravity * dt
    self.pos.y += self.y_vel * dt   
    
    if self.pos.y >= self.floor_y:
      self.pos.y = self.floor_y
      self.y_vel = 0
      self.on_ground = True 
    
    self.rect.midbottom = (round(self.pos.x), round(self.pos.y)) 
  
  def update(self, dt):
    self.move(dt)
    self.skeletons_movement(dt)
    super().update(dt)       
  
  
