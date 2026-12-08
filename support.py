import pygame
from settings import player_states, Monsters_states



def loading_player_sheets():
  return {
    state: pygame.image.load(f"assets/characters/knight/{state}.png").convert_alpha() 
    for state in player_states
  }

def loading_monsters():
    return {
        monster: {
            state: pygame.image.load(f"assets/characters/monsters/{monster}/{state}.png").convert_alpha()
            for state in states
        }
        for monster, states in Monsters_states.items()
    }


