import pygame, os, sys
from settings import WIDTH, HEIGHT
from player import Player


pygame.init() 


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tiny Battel")  

player_image = pygame.image.load('assets/characters/knight/_idle.png')
player = Player(player_image, None)

def main():
  while True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        sys.exit() 
        break
      
    pygame.display.update()
  
  pygame.quit()
  

if __name__ == "__main__":
  main() 
