import pygame

class Dot(pygame.sprite.Sprite):
    images = []
    SIZE   = 4
    COLOR_BK  = (255,255,255)
    COLOR_CIRCLE = (124,0,0)
    base_image = None

    def __init__(self, groups,pos):
        super().__init__(groups)
        if Dot.base_image == None:
            size = Dot.SIZE
            Dot.base_image  = pygame.Surface((size *2,size*2))
            pygame.draw.circle(Dot.base_image,Dot.COLOR_BK,(size,size),size)
            pygame.draw.circle(Dot.base_image,Dot.COLOR_CIRCLE,(size,size),size,1)

        self.image = Dot.base_image
        self.rect  = self.image.get_frect(center = pos)








