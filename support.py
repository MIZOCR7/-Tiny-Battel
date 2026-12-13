import pygame
from settings import PLAYER_STATES, MONSTERS_STATES 



def loading_player_sheets(type):
  return {
    state: pygame.image.load(f"assets/characters/{type}/{state}.png").convert_alpha() 
    for state in PLAYER_STATES
  }

def loading_monsters():
    return {
        monster: {
            state: pygame.image.load(f"assets/characters/monsters/{monster}/{state}.png").convert_alpha()
            for state in states
        }
        for monster, states in MONSTERS_STATES.items()
    }


def loading_terrain_tiles(tile_size=32):
    sheet = pygame.image.load("assets/world/ground.png").convert_alpha()
    width, height = sheet.get_size()
    tiles = {}

    index = 0
    for y in range(0, height, tile_size):
        for x in range(0, width, tile_size):
            tile = sheet.subsurface(pygame.Rect(x, y, tile_size, tile_size))
            if tile.get_bounding_rect().width > 0:
                tiles[f"tile_{index}"] = tile
                index += 1

    return tiles


def loading_props():
    sheet = pygame.image.load("assets/world/design.png").convert_alpha()
    rects = pygame.mask.from_surface(sheet).get_bounding_rects()
    rects.sort(key=lambda rect: (rect.y // 32, rect.x))
    return {
        f"prop_{index}": sheet.subsurface(rect)
        for index, rect in enumerate(rects)
    }


