import pygame

class cat:
    '''Initialising the catty'''
    def __init__(self, bi_game):
        '''adding the attributes to the catty'''
        self.screen = bi_game.screen
        self.screen_rect = bi_game.screen.get_rect()


        #Load the catty image and get its rect

        self.image = pygame.image.load('images/catty.bmp')
        self.image = pygame.transform.scale(self.image, (100,100))
        self.rect = self.image.get_rect()

        self.rect.bottomleft=  self.screen_rect.bottomleft


    def blitme(self):
        '''drawing the ship at the midbottom of the game window'''
        self.screen.blit(self.image, self.rect)