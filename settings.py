import pygame 

WIDTH = 1200
HEIGHT = 720 
PLAYER_HEALTH = 10


PLAYER_STATES = ['Attack', 'Death', 'Idle', 'Run', 'Take Hit', 'Jump'] 

P1_KEYS = {'left': pygame.K_a, 'right': pygame.K_d, 'jump': pygame.K_SPACE, 'attack': pygame.K_x} 
P2_KEYS = {'left': pygame.K_LEFT, 'right': pygame.K_RIGHT, 'jump': pygame.K_UP, 'attack': pygame.K_RETURN} 


MONSTERS_STATES = {
  'flying eye': ['Attack', 'Death', 'Idle', 'Run', 'Flight', 'Take Hit'], 
  'goblin': ['Attack', 'Death', 'Idle', 'Run', 'Take Hit'],
  'mushroom': ['Attack', 'Death', 'Idle', 'Run', 'Take Hit'],
  'skeleton1': ['Attack', 'Death', 'Idle', 'Shield', 'Take Hit', 'Run'],
  'skeleton2': ['Attack', 'Dead', 'Hit', "Idle", 'React', 'Run'], 
}

MONSTERS_SPEEDS = {
  'flying eye': 120 - 50,
  'goblin': 250 - 50,
  'mushroom': 50,
  'skeleton1': 130 - 50,
  'skeleton2': 180 - 50,
}


MONSTERS_HEALTH = {
  'flying eye': 4,
  'goblin': 3, 
  'mushroom': 1,
  'skeleton1': 2,
  'skeleton2': 2, 
} 
