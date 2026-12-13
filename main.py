import pygame, os, sys
from settings import WIDTH, HEIGHT
from player import Player
from support import loading_monsters, loading_player_sheets
from monsters import Monster


pygame.init() 

clock = pygame.time.Clock()

screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
pygame.display.set_caption("Tiny Battel")




def main():
  player_sheets = loading_player_sheets()
  monster_sheets = loading_monsters()
  
  all_sprites = pygame.sprite.Group() 
  monsters_group = pygame.sprite.Group()
  player = Player((200, 500), player_sheets, all_sprites, monsters_group) 
  
  monster1 = Monster((200, 0), player, monster_sheets, (all_sprites, monsters_group), monster_type='skeleton1')
  monster2 = Monster((400, 0), player, monster_sheets, (all_sprites, monsters_group), monster_type='goblin')
  monster3 = Monster((600, 0), player, monster_sheets, (all_sprites, monsters_group), monster_type='skeleton2')
  monster4 = Monster((800, 0), player, monster_sheets, (all_sprites, monsters_group), monster_type='flying eye')
  monster5 = Monster((1000, 0), player, monster_sheets, (all_sprites, monsters_group), monster_type='mushroom') 
  
  
  
  
  while True:
    dt = clock.tick(60) / 1000 
    
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        sys.exit() 
        break
    
    all_sprites.update(dt)
    
    screen.fill((30, 30, 35)) 
    all_sprites.draw(screen)
    
    for sprite in all_sprites: 
      if hasattr(sprite, 'hitbox'):
        pygame.draw.rect(screen, (255, 0, 0), sprite.hitbox, 2) 
    
    pygame.display.update() 
  
  pygame.quit()
  

if __name__ == "__main__":
  main() 
