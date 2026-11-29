import pygame
import sys
from catty import cat as c

class Bluesky:
    '''defining teh blue sky'''
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1200,800))
        
        self.cat= c(self) 
        
    def run_game(self):
        '''running the game'''
        while True:

            '''Need to check the significance of the pyagme event module'''
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.cat.rect.y -= 5
            self.screen.fill((0,0,230))
            self.cat.blitme()
            pygame.display.flip()

        

if __name__ == "__main__":

    bi = Bluesky()
    bi.run_game()