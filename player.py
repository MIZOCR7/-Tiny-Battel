import pygame
from entities import AnimatedSprites
from settings import WIDTH



class Player(AnimatedSprites):
  def __init__(
    self, pos, frames, groups, monsters_group, animation_speed=10,
    terrain_tiles=None, world_bounds=(0, WIDTH)
  ):
    super().__init__(pos, frames, groups, animation_speed) 
    self.set_state('Idle')
    
    self.monsters_group = monsters_group
    self.terrain_tiles = terrain_tiles or []
    self.world_bounds = world_bounds
    
    self.pos = pygame.math.Vector2(self.rect.midbottom) 
    self.speed = 260
    self.direction = 0
    self.y_vel = 0
    self.gravity = 1200
    self.jump_force = -550
    self.on_ground = False
    
    bounds = self.image.get_bounding_rect()
    self.foot_offset = self.image.get_height() - bounds.bottom
    self.hitbox = pygame.Rect(0, 0, round(bounds.height * 0.4), bounds.height)
    self.hitbox.midbottom = self.rect.midbottom
          
          
  def input(self):
    keys = pygame.key.get_pressed()
    self.direction = 0
    state = 'Idle'
    
    
    
    if keys[pygame.K_d]:
      self.direction = 1
      self.facing_right = True
      state = 'Run'
    elif keys[pygame.K_a]:
      self.direction = -1
      self.facing_right = False
      state = 'Run'
    elif keys[pygame.K_x]:
      state = 'Attack'

    if keys[pygame.K_SPACE] and self.on_ground:
      self.y_vel = self.jump_force
      self.on_ground = False
    
    if not self.on_ground: state = 'Jump'
    self.set_state(state) 
      
  
  def place_sprite(self):
    self.rect.midbottom = (self.hitbox.centerx, self.hitbox.bottom + self.foot_offset)
    
    
  def apply_physics(self, dt):
    self.pos.x += self.direction * self.speed * dt
    self.hitbox.midbottom = (round(self.pos.x), round(self.pos.y))
    
    for tile in self.terrain_tiles:
      if self.hitbox.colliderect(tile):
        if self.direction > 0:
          self.hitbox.right = tile.left
        elif self.direction < 0:
          self.hitbox.left = tile.right
        self.pos.x = self.hitbox.centerx

    for monster in self.monsters_group:
      if self.hitbox.colliderect(monster.hitbox):
        if self.direction > 0:
          self.hitbox.right = monster.hitbox.left
        elif self.direction < 0:
          self.hitbox.left = monster.hitbox.right 
        elif self.hitbox.centerx < monster.hitbox.centerx:
          self.hitbox.right = monster.hitbox.left
        else:
          self.hitbox.left = monster.hitbox.right
        self.pos.x = self.hitbox.centerx 

    self.pos.x = max(self.world_bounds[0], min(self.world_bounds[1], self.pos.x))
    self.hitbox.midbottom = (round(self.pos.x), round(self.pos.y))

    old_bottom = self.hitbox.bottom
    self.on_ground = False
    self.y_vel += self.gravity * dt
    self.pos.y += self.y_vel * dt

    self.hitbox.midbottom = (round(self.pos.x), round(self.pos.y))

    for tile in self.terrain_tiles:
      if self.hitbox.colliderect(tile):
        if self.y_vel > 0:
          self.hitbox.bottom = tile.top
          self.y_vel = 0
          self.on_ground = True
        elif self.y_vel < 0:
          self.hitbox.top = tile.bottom
          self.y_vel = 0
        self.pos.y = self.hitbox.bottom

    for monster in self.monsters_group:
      if self.hitbox.colliderect(monster.hitbox):
        if self.y_vel > 0 and old_bottom <= monster.hitbox.top + 10:
          self.hitbox.bottom = monster.hitbox.top
          self.y_vel = 0
          self.on_ground = True
          self.pos.y = self.hitbox.bottom
        elif self.y_vel < 0 and self.hitbox.centery > monster.hitbox.centery:
          self.hitbox.top = monster.hitbox.bottom
          self.y_vel = 0
          self.pos.y = self.hitbox.bottom

  
    if not self.on_ground and self.y_vel >= 0:
      feet = self.hitbox.move(0, 1)
      floors = list(self.terrain_tiles) + [monster.hitbox for monster in self.monsters_group]
      for floor in floors:
        if feet.colliderect(floor) and self.hitbox.bottom <= floor.top:
          self.hitbox.bottom = floor.top
          self.pos.y = self.hitbox.bottom
          self.y_vel = 0
          self.on_ground = True
          break

    self.place_sprite()

    
  
  def update(self, dt):
    self.input() 
    self.apply_physics(dt) 
    super().update(dt) 
    self.place_sprite() 
