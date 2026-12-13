import pygame
from settings import PLAYER_STATES, MONSTERS_STATES 



def loading_player_sheets():
  return {
    state: pygame.image.load(f"assets/characters/knight/{state}.png").convert_alpha() 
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


