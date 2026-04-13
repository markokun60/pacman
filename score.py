import pygame
import os
from settings import *

class Score(pygame.sprite.Sprite):
    images = {}
    def __init__(self,groups,pos,value):
        super().__init__(groups)
        self.image = Score.images[value]
        self.rect  = self.image.get_frect(center = pos)
        self.speed = 0.2

    def move(self,dt):
        rect = self.rect.copy()
        rect.y += dt * self.speed
        if rect.bottom >= WINDOW_HEIGHT - BOTTOM_EDGE:
            return False
        
        self.rect = rect
        return True


    def update(self,dt):
        if not self.move(dt):
            self.kill()
  
        
def load_score_images():
    for folder_path, sub_folders, file_names in os.walk(os.path.join(ASSET_FOLDER, "scores")):
        if file_names:
            for file_name in sorted(file_names, key= lambda name: int(name.split('.')[0])):
                full_path = os.path.join(folder_path, file_name)
                surf = pygame.image.load(full_path).convert_alpha()
                surf = pygame.transform.scale(surf,(CELL_SIZE,CELL_SIZE))
                img_name = os.path.splitext(file_name)[0]
                #name = os.path.splitext(os.path.basename("/path/to/file.txt"))[0]
                #print(img_name)
                value = int(img_name)
                Score.images[value] = surf




