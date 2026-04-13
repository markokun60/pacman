import pygame
import random
from settings import *
class SpaceBG:

    def __init__(self,width:int,height:int):
        self.image = pygame.Surface((width,height))
        for i in range(100):
            x = random.randint(2,width)
            y = random.randint(2,height)
            clr = random.choice([WHITE,RED,ORANGE,YELLOW,GREEN,CYAN,BLUE])
            r = random.choice([0.5,1,1.5,2,2.5,3])
            pygame.draw.circle(self.image,clr,(x,y),r)
