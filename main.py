import pygame, sys, json
from settings import WIDTH, HEIGHT, P1_KEYS, P2_KEYS
from player import Player
from support import loading_monsters, loading_player_sheets, loading_props, loading_terrain_tiles
from monsters import Monster
from proposal import proposal 


pygame.init() 

clock = pygame.time.Clock()

screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
pygame.display.set_caption("Tiny Battel") 

font = pygame.font.SysFont('Arial', 32) 

def clamp_camera(position, world_start, world_end, viewport_size):
  return max(world_start, min(max(world_start, world_end - viewport_size), position))


def main():
  
  player1_head = pygame.image.load('assets/characters/HUD/player1.png') 
  player2_head = pygame.image.load('assets/characters/HUD/player2.png')
  player1_head_rect = player1_head.get_rect(topleft=(20, 20))
  player2_head_rect = player2_head.get_rect(topright=(WIDTH - 20, 20)) 
  
  
  player1_sheets = loading_player_sheets('knight') 
  player2_sheets = loading_player_sheets('player2') 
  monster_sheets = loading_monsters()
  with open("level_1.json", "r") as level_file:
    level_data = json.load(level_file)

  tile_size = level_data.get("tile_size", 32)
  terrain_images = loading_terrain_tiles(tile_size)
  prop_images = loading_props()
  terrain_tiles = []
  terrain_draw_data = []
  for position, tile_name in level_data.get("terrain", {}).items():
    x, y = map(int, position.split(","))
    image = terrain_images[tile_name]
    rect = image.get_rect(topleft=(x, y))
    terrain_tiles.append(rect)
    terrain_draw_data.append((image, rect))

  if terrain_tiles:
    world_left = min(tile.left for tile in terrain_tiles)
    world_top = min(tile.top for tile in terrain_tiles)
    world_right = max(tile.right for tile in terrain_tiles)
    world_bottom = max(tile.bottom for tile in terrain_tiles) + 1000 
  else:
    world_left, world_top = 0, 0
    world_right, world_bottom = WIDTH, HEIGHT
  world_bounds = (world_left, world_right)
  
  all_sprites = pygame.sprite.Group()  
  monsters_group = pygame.sprite.Group()
  spawn = level_data.get('player') or {'x': 200, 'y': 400}
  player = Player(
    (spawn['x'], spawn['y']), player1_sheets, all_sprites, monsters_group,
    terrain_tiles=terrain_tiles, world_bounds=world_bounds, controls=P1_KEYS
  ) 
  player2 = Player(
    (spawn['x'] + 70, spawn['y']), player2_sheets, all_sprites, monsters_group, terrain_tiles=terrain_tiles, world_bounds=world_bounds, controls=P2_KEYS
    )   
  players = [player, player2]
  
  for monster_data in level_data.get("monsters", []): 
    Monster(
      (monster_data["x"], monster_data["y"]),
      players, 
      monster_sheets,
      (all_sprites, monsters_group),
      monster_type=monster_data["type"],
      terrain_tiles=terrain_tiles,
      world_bounds=world_bounds
    )
  
  props = [
    (prop_images[prop_data["name"]], prop_data["x"], prop_data["y"])
    for prop_data in level_data.get("props", [])
  ]

  proposal_scene = proposal()
  while True:
    dt = min(clock.tick(60) / 1000, 1 / 30) 
    
    
    
    
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        sys.exit() 
        break
      if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
        return 
      
    for p in players:
      if p.rect.top > world_bottom:
        p.health = 0 
    for monster in list(monsters_group):
      if monster.rect.top > world_bottom:
        monster.kill() 
        
    alive = [p for p in players if p.health > 0] 
    if len(alive) == 2:
      for p, other in ((player, player2), (player2, player)):
        p.world_bounds = (
          max(world_left, other.pos.x - (WIDTH - 150)),
          min(world_right, other.pos.x + (WIDTH - 150))
        ) 
    else:
      for p in alive:
        p.world_bounds = world_bounds 
    
    both_alive = len(alive) == 2
    won = both_alive and not monsters_group
    if both_alive and monsters_group: 
      all_sprites.update(dt) 
    elif not both_alive:
      for p in players:
        if p.health <= 0: 
          p.set_state('Death', loop=False)
          p.animate(dt)
          p.place_sprite() 
      for monster in monsters_group:
        if monster.health > 0:
          monster.set_state("Idle")
          monster.animate(dt) 
    else:
      proposal_scene.update(dt) 
    
    screen.fill((30, 30, 35)) 
    followed = alive or players 
    centerx = sum(p.rect.centerx for p in followed) // len(followed)
    centery = sum(p.rect.centery for p in followed) // len(followed) 
    camera_x = clamp_camera(
      centerx - WIDTH // 2, world_left, world_right, WIDTH
    ) 
    camera_y = clamp_camera(
      centery - HEIGHT // 2, world_top, world_bottom, HEIGHT 
    ) 
    
    for image, rect in terrain_draw_data:
      screen.blit(image, (rect.x - camera_x, rect.y - camera_y))
    for image, x, y in props:
      screen.blit(image, (x - camera_x, y - camera_y))
    for sprite in all_sprites:
      screen.blit(sprite.image, (sprite.rect.x - camera_x, sprite.rect.y - camera_y)) 
      
      
    p1_spacing = player1_head.get_width() + 8
    for i in range(max(0, player.health)):
      screen.blit(player1_head, (player1_head_rect.x + i * p1_spacing, player1_head_rect.y)) 
    
    p2_spacing = player2_head.get_width() + 8
    for i in range(max(0, player2.health)):
      screen.blit(player2_head, (player2_head_rect.x - i * p2_spacing, player2_head_rect.y)) 
      
    p1_kills = font.render(f"Kills: {player.kills}", True, (255, 255, 255)) 
    p2_kills = font.render(f"Kills: {player2.kills}", True, (255, 255, 255)) 
    screen.blit(p1_kills, (20, player1_head_rect.bottom + 8)) 
    screen.blit(p2_kills, p2_kills.get_rect(topright=(WIDTH - 20, player2_head_rect.bottom + 8))) 

    left = font.render(f"Monsters: {len(monsters_group)}", True, (255, 255, 255)) 
    screen.blit(left, left.get_rect(midtop=(WIDTH // 2, 20))) 
    
    
    
    if not alive or not monsters_group: 
      message = 'Game Over' if not alive else "You Win!"
      text = font.render(message + "   Press R to restart", True, (255, 255, 0)) 
      screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT//2))) 
    
    if won:
      proposal_scene.draw(screen, font)
    elif not both_alive:
      text = font.render("Game Over - you both must survive! Press R to restart", True, (255, 255, 0)) 
      
      screen.blit(text, text.get_rect(center=(WIDTH//2, HEIGHT//2))) 
    
    pygame.display.update() 
  
  pygame.quit()
  

if __name__ == "__main__":
  while True:
    main() 
