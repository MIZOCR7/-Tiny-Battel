import pygame
from entities import AnimatedSprites
from settings import MONSTERS_SPEEDS, MONSTERS_HEALTH 


class Monster(AnimatedSprites):
  def __init__(self, pos, sheets, groups, monster_type='goblin', animation_speed=10):
    super().__init__(pos, sheets, groups, animation_speed) 
    
    self.direction = 1 
    self.monster_type = monster_type
    self.speed = MONSTERS_SPEEDS[self.monster_type] 
    
