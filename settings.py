

WIDTH = 1200
HEIGHT = 720 



PLAYER_STATES = ['Attack', 'Death', 'Idle', 'Run', 'Take Hit', 'Jump'] 

MONSTERS_STATES = {
  'flying eye': ['Attack', 'Death', 'Flight', 'Take Hit'],
  'goblin': ['Attack', 'Death', 'Idle', 'Run', 'Take Hit'],
  'mushroom': ['Attack', 'Death', 'Idle', 'Run', 'Take Hit'],
  'skeleton1': ['Attack', 'Death', 'Idle', 'Shield', 'Take Hit', 'Walk'],
  'skeleton2': ['Attack', 'Dead', 'Hit', "idle", 'React', 'Walk'], 
}

MONSTERS_SPEEDS = {
  'flying eye': 7,
  'goblin': 3, 
  'mushroom': 1,
  'skeleton1': 5,
  'skeleton2': 5, 
} 

MONSTERS_HEALTH = {
  'flying eye': 4,
  'goblin': 3, 
  'mushroom': 1,
  'skeleton1': 2,
  'skeleton2': 2, 
} 
