import pygame, sys, json
from settings import WIDTH, HEIGHT
from player import Player
from support import loading_monsters, loading_player_sheets, loading_props, loading_terrain_tiles
from monsters import Monster


pygame.init() 

clock = pygame.time.Clock()

screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
pygame.display.set_caption("Tiny Battel") 


def clamp_camera(position, world_start, world_end, viewport_size):
  return max(world_start, min(max(world_start, world_end - viewport_size), position))


def main():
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
    world_bottom = max(tile.bottom for tile in terrain_tiles)
  else:
    world_left, world_top = 0, 0
    world_right, world_bottom = WIDTH, HEIGHT
  world_bounds = (world_left, world_right)
  
  all_sprites = pygame.sprite.Group() 
  monsters_group = pygame.sprite.Group()
  player = Player(
    (200, 400), player1_sheets, all_sprites, monsters_group,
    terrain_tiles=terrain_tiles, world_bounds=world_bounds 
  ) 
  player2 = Player(
    (400, 400), player2_sheets, all_sprites, monsters_group, terrain_tiles=terrain_tiles, world_bounds=world_bounds) 
  
  for monster_data in level_data.get("monsters", []): 
    Monster(
      (monster_data["x"], monster_data["y"]),
      player, 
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

  while True:
    dt = clock.tick(60) / 1000 
    
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        sys.exit() 
        break
    
    all_sprites.update(dt)
    
    screen.fill((30, 30, 35)) 
    camera_x = clamp_camera(
      player.rect.centerx - WIDTH // 2, world_left, world_right, WIDTH
    )
    camera_y = clamp_camera(
      player.rect.centery - HEIGHT // 2, world_top, world_bottom, HEIGHT
    )

    for image, rect in terrain_draw_data:
      screen.blit(image, (rect.x - camera_x, rect.y - camera_y))
    for image, x, y in props:
      screen.blit(image, (x - camera_x, y - camera_y))
    for sprite in all_sprites:
      screen.blit(sprite.image, (sprite.rect.x - camera_x, sprite.rect.y - camera_y))
    
    pygame.display.update() 
  
  pygame.quit()
  

if __name__ == "__main__":
  main() 
