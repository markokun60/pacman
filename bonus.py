import pygame
import os
import time
from settings import *

class Bonus:
    KEY_NAME  = 'name'
    KEY_SCORE = 'score'
    KEY_IMAGE = 'image'

    FRUITS = { 
        0: {KEY_NAME:"cherry"    ,KEY_SCORE:  100,KEY_IMAGE:None},
        1: {KEY_NAME:"strawberry",KEY_SCORE:  300,KEY_IMAGE:None},
        2: {KEY_NAME:"orange"    ,KEY_SCORE:  500,KEY_IMAGE:None},
        3: {KEY_NAME:"apple"     ,KEY_SCORE:  700,KEY_IMAGE:None},
        4: {KEY_NAME:"melon"     ,KEY_SCORE: 1000,KEY_IMAGE:None},
        5: {KEY_NAME:"galboss"   ,KEY_SCORE: 2000,KEY_IMAGE:None},
        6: {KEY_NAME:"bell"      ,KEY_SCORE: 3000,KEY_IMAGE:None},
        7: {KEY_NAME:"key"       ,KEY_SCORE: 5000,KEY_IMAGE:None} 
    }

    LEVELS = {
        1 : 0,
        2 : 1, 
        3 : 2,
        4 : 2,
        5 : 3,
        6 : 3,
        7 : 4, 
        8 : 4, 
        9 : 5,
        10: 5,
        11: 6,
        12: 6,
        13: 7
    }
    def __init__(self,pos):
        self.pos = pos
        self._load_images()
        self.is_active = False

    def set_level(self,level):
        self.level = level + 1
        self._set_for_index()
        self.is_active = False

    def _set_for_index(self):
        index = self.level
        if index >= len(Bonus.LEVELS):
            index = len(Bonus.LEVELS) - 1
        index = Bonus.LEVELS[index]

        self.fruit = Bonus.FRUITS[index] 
        self.image = self.fruit[Bonus.KEY_IMAGE]
        self.score = self.fruit[Bonus.KEY_SCORE]
        self.rect  = self.image.get_frect(center = self.pos)
    
    def _load_images(self):
        for id in Bonus.FRUITS.keys():
            fruit = Bonus.FRUITS[id]
            name  = fruit[Bonus.KEY_NAME]
            path  = os.path.join(ASSET_FOLDER,IMAGES_FOLDER,'bonus',f'{name}.png')
            img   = pygame.image.load(path).convert_alpha()
            img   = pygame.transform.scale(img,(CELL_SIZE,CELL_SIZE))
            fruit[Bonus.KEY_IMAGE] = img 

    def activate(self,f):
        self.is_active = f
        if self.is_active:
            self.active_time = time.time()

    def draw(self,screen):
        screen.blit(self.image,self.pos)

    def update(self):
        if self.is_active:
            dt = time.time() - self.active_time
            if dt >= 10:
                self.is_active = False






