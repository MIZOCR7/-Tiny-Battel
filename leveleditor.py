import pygame, sys, json


pygame.init()


WIDTH = 1280
HEIGHT = 720 
TILE_SIZE = 32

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

def draw(x, y):
  tiles_on_screen = {}
  screen.blit(props_dict['prop_3'], (x, y)) 
  

def save_level(placed_terrain, placed_props, filename="level_1.json"):
    data = {
        "tile_size": TILE_SIZE,
        "terrain": {f"{x},{y}": name for (x, y), name in placed_terrain.items()},
        "props": [{"name": name, "x": x, "y": y} for name, x, y in placed_props]
    }
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Level saved to {filename}!") 



def main():
  while True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()
      if event.type == pygame.MOUSEBUTTONDOWN:
        x, y = pygame.mouse.get_pos() 
        if event.button == 1:
          draw(x,y)
        if event.button == 3:
          pass 
        
        
      pygame.display.update() 
    

if __name__ == "__main__": 
  main() 
