import pygame
from entities import AnimatedSprites
from settings import WIDTH, PLAYER_HEALTH



class Player(AnimatedSprites):
  def __init__(
    self, pos, frames, groups, monsters_group, animation_speed=10,
    terrain_tiles=None, world_bounds=(0, WIDTH), controls=None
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
    
    self.health = PLAYER_HEALTH
    self.controls = controls
    self.kills = 0 
    self.already_hit = set()
    
    bounds = self.image.get_bounding_rect()
    self.foot_offset = self.image.get_height() - bounds.bottom
    self.hitbox = pygame.Rect(0, 0, round(bounds.height * 0.4), bounds.height)
    self.hitbox.midbottom = self.rect.midbottom
          
          
  def input(self):
    keys = pygame.key.get_pressed()
    self.direction = 0
    state = 'Idle'
    
    if keys[self.controls['right']]:
      self.direction = 1
      self.facing_right = True 
      state = 'Run'
    elif keys[self.controls['left']]:
      self.direction = -1 
      self.facing_right = False 
      state = 'Run' 
    
    
    if keys[self.controls['jump']] and self.on_ground:
      self.y_vel = self.jump_force
      self.on_ground = False
    
    if not self.on_ground: state = 'Jump'
    if self.state == 'Attack' and not self.animation_finished:
      return
    if keys[self.controls['attack']]:
      self.state = '' 
      self.already_hit.clear()
      self.set_state('Attack', loop=False) 
    else:
      self.set_state(state) 
  
  def take_hit(self, damage):
    self.health = max(0, self.health - damage)
    
  def strike(self):
    if self.state != 'Attack' or self.animation_finished:
      return 
    box = self.hitbox.inflate(45, 0) 
    box.x += 22 if self.facing_right else -22 
    for monster in self.monsters_group:
      if monster not in self.already_hit and box.colliderect(monster.hitbox):
        was_alive = monster.health > 0
        monster.take_hit(1)
        self.already_hit.add(monster)
        if was_alive and monster.health <= 0:
          self.kills += 1 
      
  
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
    if self.health > 0:
      self.input()
      self.strike()
    else:
      self.direction = 0
      self.set_state('Death', loop=False) 
    self.apply_physics(dt) 
    super().update(dt) 
    self.place_sprite() 
