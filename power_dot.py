import pygame
import os
from settings import *

class PowerDot(pygame.sprite.Sprite):
    images = []
    def __init__(self, groups,pos):
        super().__init__(groups)
        self.frame_index = 0
        self.image = PowerDot.images[self.frame_index]
        self.rect  = self.image.get_frect(center = pos)
        self.frame_duration = 0

    def update(self,dt):
        self.frame_duration += dt
        if self.frame_duration < 100:
            return

        self.frame_duration = 0
       
        self.frame_index += 1
        if self.frame_index >= len(PowerDot.images):
            self.frame_index = 0

        self.image = PowerDot.images[self.frame_index]

def load_power_dot_images():
    for folder_path, sub_folders, file_names in os.walk(os.path.join(ASSET_FOLDER, "powerup")):
        if file_names:
            for file_name in sorted(file_names, key= lambda name: int(name.split('.')[0])):
                full_path = os.path.join(folder_path, file_name)
                surf = pygame.image.load(full_path).convert_alpha()
                surf = pygame.transform.scale(surf,(CELL_SIZE,CELL_SIZE))
                PowerDot.images.append(surf)






