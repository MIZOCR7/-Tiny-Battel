import pygame
from entities import AnimatedSprites
from settings import MONSTERS_SPEEDS, MONSTERS_HEALTH, WIDTH
import math


class Monster(AnimatedSprites):
  def __init__(
    self, pos, players, monster_sheets, groups, monster_type='skeleton1',
    animation_speed=10, terrain_tiles=None, world_bounds=(0, WIDTH) 
  ):
    super().__init__(pos, monster_sheets[monster_type], groups, animation_speed) 
    
    self.set_state('Idle') 
    self.pos = pygame.math.Vector2(self.rect.midbottom) 
    self.monster_type = monster_type
    self.gravity = 750
    self.terrain_tiles = terrain_tiles or []
    self.world_bounds = world_bounds
    
    self.speed = MONSTERS_SPEEDS[monster_type] 
    self.health = MONSTERS_HEALTH[monster_type] 
    
    self.check_rect = pygame.Rect(100, 80, 150, 100)
    
    self.players = players
    self.player = players[0] 
    
    self.direction = -1 
    self.facing_right = False 
    self.on_ground = False
    self.y_vel = 0 
    self.timer = 0 
    
    
    body = self.animations['Idle'][0]
    width = min(body.get_width(), int(body.get_height() * 0.6))
    self.hitbox = pygame.Rect(0, 0, width, body.get_height())
    self.hitbox.midbottom = self.rect.midbottom 
    
    
    if monster_type == 'goblin':
      self.hitbox.inflate_ip(0, -10)
      self.hitbox.midbottom = self.rect.midbottom 
 
    
    
    self.is_flying = monster_type in ('flying eye',) 
    if self.is_flying:
      self.hover_y = self.pos.y
      
    self.behaviors = {
      'skeleton1': self.ai_patrol_chase,
      'skeleton2': self.ai_agressive_rusher,
      'goblin': self.ai_leap_charger,
      'flying eye': self.ai_swoop_flyer,
      'mushroom': self.ai_ambush_tank,
    }
    
    self.change_state('Run') 
    
    self.attack_cooldown = 0
    
    
  
  def take_hit(self, damage):
    if self.health <= 0:
      return 
    self.health -= damage 
    if self.health <= 0:
      self.set_state('Dead' if 'Dead' in self.animations else 'Death', loop=False)
    else:
      self.state = ''
      self.set_state('Hit' if 'Hit' in self.animations else 'Take Hit', loop=False) 
  
  def change_state(self, new_state):
    if getattr(self, 'state', None) != new_state:
      self.set_state(new_state) 
      
  def distance_to_player(self):
    dx = self.player.rect.centerx - self.rect.centerx 
    dy = self.player.rect.centery - self.rect.centery 
    
    return dx, dy  
  
  def ai_patrol_chase(self, dt):
    
    dx, _ = self.distance_to_player() 
    if abs(dx) < 55:
      self.direction = 0
      self.change_state('Attack') 
    elif abs(dx) < 250:
      self.direction = 1 if dx > 0 else -1
      self.change_state('Run') 
    else:
      if self.rect.right >= self.world_bounds[1] - 20:
        self.direction = -1 
      elif self.rect.left <= self.world_bounds[0] + 20:
        self.direction = 1
      self.change_state('Run') 
      
  def ai_agressive_rusher(self, dt):
    dx, _ = self.distance_to_player() 
    if abs(dx) < 50:
      self.direction = 0
      self.change_state('Attack') 
    else:
      self.direction = 1 if dx > 0 else -1 
      self.change_state('Run') 
  
  def ai_leap_charger(self, dt): 
    dx, _ = self.distance_to_player() 
    
    self.timer += dt
    if abs(dx) < 300:
      self.direction = 1 if dx > 0 else -1 
      if self.on_ground and self.timer >= 1.4: 
        self.y_vel = -340 
        self.on_ground = False 
        self.timer = 0
      self.change_state('Attack' if abs(dx) < 55 else 'Run') 
    else:
      self.direction = 0
      self.change_state('Idle')    
      
  def ai_swoop_flyer(self, dt):
    dx, _ = self.distance_to_player()
    self.timer += dt * 4 
    self.direction = 1 if dx > 0 else -1 
    
    target_y = self.player.rect.centery if abs(dx) < 180 else self.hover_y + math.sin(self.timer) * 35
    self.pos.y += (target_y - self.pos.y) * 3 * dt 
    self.change_state('Attack' if abs(dx) < 55 else 'Run') 
  
  def ai_ambush_tank(self, dt):
    dx, _ = self.distance_to_player()
    if abs(dx) < 55:
      self.direction = 0
      self.change_state('Attack') 
    elif abs(dx) < 160:
      self.direction = 1 if dx > 0 else -1
      self.change_state('Run') 
    else:
      self.direction = 0
      self.change_state('Idle') 
  
  
  
  def move(self, dt):
    if self.direction != 0:
      self.facing_right = self.direction > 0
    
    self.pos.x += self.direction * self.speed * dt 

    self.rect.midbottom = (round(self.pos.x), round(self.pos.y)) 
    self.hitbox.midbottom = self.rect.midbottom 

    if not self.is_flying:
      for tile in self.terrain_tiles:
        if self.hitbox.colliderect(tile):
          if self.direction > 0:
            self.hitbox.right = tile.left
          elif self.direction < 0:
            self.hitbox.left = tile.right
          self.rect.midbottom = self.hitbox.midbottom
          self.pos.x = self.rect.midbottom[0]
        
    player_box = getattr(self.player, 'hitbox', self.player.rect) 
    if (self.hitbox.colliderect(player_box)
        and player_box.bottom > self.hitbox.top + 12):
      if self.hitbox.centerx < player_box.centerx: 
        self.hitbox.right = player_box.left 
      else:
        self.hitbox.left = player_box.right 
        
    self.pos.x = self.hitbox.midbottom[0]
    self.pos.x = max(self.world_bounds[0], min(self.world_bounds[1], self.pos.x))
    self.rect.midbottom = (round(self.pos.x), round(self.pos.y))
    self.hitbox.midbottom = self.rect.midbottom 

    if not self.is_flying:
      self.on_ground = False
      self.y_vel += self.gravity * dt
      self.pos.y += self.y_vel * dt
      self.rect.midbottom = (round(self.pos.x), round(self.pos.y))
      self.hitbox.midbottom = self.rect.midbottom

      for tile in self.terrain_tiles:
        if self.hitbox.colliderect(tile):
          if self.y_vel > 0:
            self.hitbox.bottom = tile.top
            self.y_vel = 0
            self.on_ground = True
          elif self.y_vel < 0:
            self.hitbox.top = tile.bottom
            self.y_vel = 0
          self.rect.midbottom = self.hitbox.midbottom
          self.pos.y = self.rect.midbottom[1]
    
  def take_hit(self, damage):
    if self.health <= 0:
      return 
    self.health -= damage
    if self.health <= 0:
      self.set_state('Dead' if 'Dead' in self.animations else 'Death', loop=False)
    else:
      self.state = ''
      self.set_state('Hit' if 'Hit' in self.animations else 'Take Hit', loop=False) 
     
  
  def get_hit(self):
    if self.player.state == 'Attack' and self.player.hitbox.colliderect(self.rect):
      self.health -= 1 
    if self.health <= 0: 
      self.set_state('Death')
  
  
  
  def update(self, dt): 
    if self.health <= 0:
      self.animate(dt)
      if self.animation_finished:
        self.kill() 
      return 
    if self.state in ('Hit', 'Take Hit') and not self.animation_finished:
      self.animate(dt)
      return 
    alive = [p for p in self.players if p.health > 0]
    if alive:
      self.player = min(alive, key=lambda p: abs(p.rect.centerx - self.rect.centerx))
      
    
    behavoir = self.behaviors.get(self.monster_type, self.ai_patrol_chase)
    if alive and self.hitbox.inflate(60,0).colliderect(self.player.hitbox):
      self.direction = 0
      self.facing_right = self.player.hitbox.centerx > self.hitbox.centerx
      self.change_state("Attack")
    else:
      behavoir(dt) 
    self.move(dt)
    if self.attack_cooldown > 0:
      self.attack_cooldown -= dt 
    player_box = getattr(self.player, 'hitbox', self.player.rect)
    if self.state == 'Attack' and self.hitbox.inflate(60,0).colliderect(player_box):
      half_swing = len(self.animations['Attack']) // 2
      if self.attack_cooldown <= 0 and self.frame_index >= half_swing:
        self.attack_cooldown = 1.0
        self.player.take_hit(1) 
    super().update(dt) 
  
  
