import pygame
import sys
from game import Game
from settings import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Neon Strike")
    
    game = Game(screen)
    result = game.run()
    
    if result == "GAMEOVER":
        print(f"Game Over! Final Score: {game.score}")
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()