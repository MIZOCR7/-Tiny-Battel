import pygame, sys, json, os


pygame.init()

font = pygame.font.SysFont("Arial", 18) 

WIDTH = 1280
HEIGHT = 720 
TILE_SIZE = 32
FPS = 60
CAMERA_SPEED = 500 

clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
pygame.display.set_caption("Level Editor") 

def load_grid_tileset(image_path, tile_size):
    sheet = pygame.image.load(image_path).convert_alpha()
    width, height = sheet.get_size()
    tiles = {}
    
    index = 0
    for y in range(0, height, tile_size):
      for x in range(0, width, tile_size):
        rect = pygame.Rect(x, y, tile_size, tile_size)
        tile = sheet.subsurface(rect)
        
        if tile.get_bounding_rect().width > 0:
            tiles[f"tile_{index}"] = tile
            index += 1
                
    return tiles
  

def load_irregular_sprites(image_path):
    sheet = pygame.image.load(image_path).convert_alpha() 
    mask = pygame.mask.from_surface(sheet)
    
    rects = mask.get_bounding_rects()
    
    rects.sort(key=lambda r: (r.y // 32, r.x)) 
    
    sprites = {}
    for index, rect in enumerate(rects):
        sprites[f"prop_{index}"] = sheet.subsurface(rect)
    
    return sprites

props_dict = load_irregular_sprites("assets/world/design.png")
terrain_dict = load_grid_tileset("assets/world/ground.png", tile_size=TILE_SIZE)

terrain_keys = list(terrain_dict.keys())
prop_keys = list(props_dict.keys()) 

  

def save_level(placed_terrain, placed_props, filename="level_1.json"):
    data = {
        "tile_size": TILE_SIZE,
        "terrain": {f"{x},{y}": name for (x, y), name in placed_terrain.items()},
        "props": [{"name": name, "x": x, "y": y} for name, x, y in placed_props]
    }
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Level saved to {filename}!") 


def load_level(filename="level_1.json"):
    if not os.path.exists(filename):
        print("No save file found!")
        return {}, []
    with open(filename, "r") as f:
        data = json.load(f)
    
    loaded_terrain = {}
    for pos_str, name in data.get("terrain", {}).items():
        x, y = map(int, pos_str.split(","))
        loaded_terrain[(x, y)] = name
        
    loaded_props = [(p["name"], p["x"], p["y"]) for p in data.get("props", [])]
    print(f"Level loaded from {filename}!")
    return loaded_terrain, loaded_props


def draw_grid(camera_x, camera_y):
  start_x = -(camera_x % TILE_SIZE)
  start_y = -(camera_y % TILE_SIZE)
  for x in range(start_x, WIDTH, TILE_SIZE):
    pygame.draw.line(screen, (50,50,50), (x, 0), (x, HEIGHT))
  for y in range(start_y, HEIGHT, TILE_SIZE):
    pygame.draw.line(screen, (50,50,50), (0, y), (WIDTH, y))



def main():
  placed_terrain = {}
  placed_props = []
  
  mode = 'terrain'
  terrain_idx = 0
  prop_idx = 0
  camera_x = 0
  camera_y = 0
  dragging = False
  
  while True:
    delta_seconds = clock.tick(FPS) / 1000
    mx, my = pygame.mouse.get_pos()
    world_x = mx + camera_x
    world_y = my + camera_y
    grid_x = (world_x // TILE_SIZE) * TILE_SIZE
    grid_y = (world_y // TILE_SIZE) * TILE_SIZE
    
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_TAB:
          mode = 'prop' if mode == 'terrain' else 'terrain'
        elif event.key == pygame.K_s:
          save_level(placed_terrain, placed_props)
        elif event.key == pygame.K_l:
          placed_terrain, placed_props = load_level() 
      
      if event.type == pygame.MOUSEWHEEL:
        if mode == 'terrain' and terrain_keys:
          terrain_idx = (terrain_idx + event.y) % len(terrain_keys)
        if mode == 'prop' and prop_keys:
          prop_idx = (prop_idx + event.y) % len(prop_keys)
      
      if event.type == pygame.MOUSEBUTTONDOWN:
        if event.button == 2:
          dragging = True
        elif event.button == 1 and mode == 'prop' and prop_keys:
          placed_props.append((prop_keys[prop_idx], world_x, world_y))
        elif event.button == 3 and mode == 'prop':
          for i in range(len(placed_props) -1 , -1, -1):
            name, px, py = placed_props[i] 
            rect = props_dict[name].get_rect(topleft=(px - camera_x, py - camera_y))
            if rect.collidepoint(mx, my):
              placed_props.pop(i)
              break 
      if event.type == pygame.MOUSEBUTTONUP and event.button == 2:
        dragging = False
      if event.type == pygame.MOUSEMOTION and dragging:
        camera_x -= event.rel[0]
        camera_y -= event.rel[1]
    
    keys = pygame.key.get_pressed()
    move_left = keys[pygame.K_LEFT] or keys[pygame.K_a]
    move_right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
    camera_x += int((int(move_right) - int(move_left)) * CAMERA_SPEED * delta_seconds)

    mx, my = pygame.mouse.get_pos()
    world_x = mx + camera_x
    world_y = my + camera_y
    grid_x = (world_x // TILE_SIZE) * TILE_SIZE
    grid_y = (world_y // TILE_SIZE) * TILE_SIZE
    mouse_buttons = pygame.mouse.get_pressed()
    if mode == 'terrain' and terrain_keys:
      if mouse_buttons[0]:
        placed_terrain[(grid_x, grid_y)] = terrain_keys[terrain_idx] 
      elif mouse_buttons[2]:
        placed_terrain.pop((grid_x, grid_y), None)
      
    screen.fill((30, 30, 35))
    draw_grid(camera_x, camera_y)

    viewport = pygame.Rect(0, 0, WIDTH, HEIGHT)
    for (x, y), name in placed_terrain.items():
      screen_x, screen_y = x - camera_x, y - camera_y
      if viewport.colliderect(pygame.Rect(screen_x, screen_y, TILE_SIZE, TILE_SIZE)):
        screen.blit(terrain_dict[name], (screen_x, screen_y))
    for name, x, y in placed_props:
      screen_x, screen_y = x - camera_x, y - camera_y
      if viewport.colliderect(props_dict[name].get_rect(topleft=(screen_x, screen_y))):
        screen.blit(props_dict[name], (screen_x, screen_y))

    if mode == 'terrain' and terrain_keys:
      preview = terrain_dict[terrain_keys[terrain_idx]].copy()
      preview.set_alpha(150)
      screen.blit(preview, (grid_x - camera_x, grid_y - camera_y))
      current_item = terrain_keys[terrain_idx]
    elif mode == 'prop' and prop_keys:
      preview = props_dict[prop_keys[prop_idx]].copy()
      preview.set_alpha(150)
      screen.blit(preview, (mx, my))
      current_item = prop_keys[prop_idx]
    else:
      current_item = 'None'

    ui_text = (
      f"Mode: {mode.upper()} (TAB) | Selected: {current_item} (Scroll) | "
      "Left: Place | Right: Delete | Arrows/A-D: Camera | Middle-drag: Pan | S: Save | L: Load"
    )
    text_surf = font.render(ui_text, True, (255, 255, 255))
    screen.blit(text_surf, (10, 10))
    pygame.display.update() 
    

if __name__ == "__main__": 
  main() 
