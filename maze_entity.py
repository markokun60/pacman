import pygame
import random
import os
import time
from settings import * 
from maze     import Maze 

class MazeEntity(pygame.sprite.Sprite):
    sound_manger = None

    def __init__(self, group_name,groups,maze,states,name):
        super().__init__(groups)
        self.name   = name
        self.maze   = maze
        self.states = states
        self.load_images(group_name)

        self.image = self.frames[UP][0]
        self.rect = pygame.rect.FRect(0,0,maze.cell_size,maze.cell_size)
        #self.rect  = self.image.get_frect(center = (0,0))
     
        self.state = UP
        self.frame_index = 0
        self.row = 0
        self.col = 0
        #self.speed = 100
        self.frequency = 12
        self.speed_normal = CELL_SIZE / self.frequency
        self.speed      = self.speed_normal
        self.speed_fast = self.speed_normal+1
        self.speed_slow = self.speed / 2
        
        self.start_pos = (0,0)
        self.frame_change_time = time.time()

    def get_default_image(self):
        return  self.frames[UP][0]

    def get_start_rect(self):
         rect_start = self.maze.get_rect(self.start_pos[0],self.start_pos[1])
         return rect_start

    def load_images(self,group_name):
        self.frames = {} 
        for state in self.states:
            self.frames[state] = []

        size = self.maze.cell_size
        for state in self.frames.keys():
            for folder_path, sub_folders, file_names in os.walk(os.path.join(ASSET_FOLDER, group_name, state)):
                if file_names:
                    for file_name in sorted(file_names, key= lambda name: int(name.split('.')[0])):
                        full_path = os.path.join(folder_path, file_name)
                        surf = pygame.image.load(full_path).convert_alpha()
                        if surf.get_height() != IMAGE_SIZE or surf.get_height() != IMAGE_SIZE:
                            surf = pygame.transform.scale(surf,(IMAGE_SIZE,IMAGE_SIZE))
                        self.frames[state].append(surf)  
    
    def collision_wall(self,rect):
        for block in self.maze.blocks:
            if rect.colliderect(block):
                #
                #print(rect,block)
                return True
        return False
    
    def move_next(self):
        rect = self.rect.copy()
      
        if self.state == UP:
            rect.y -= self.speed
        elif self.state == DOWN:
            rect.y += self.speed
        elif self.state == LEFT:
            rect.x -= self.speed
        elif self.state == RIGHT:
            rect.x += self.speed
        else:
            self.rect.center = self.maze.put_in_correct_place(rect.centerx,rect.centery).center
            return None
        
        if rect.x < self.maze.rect.left:
            r = self.maze.get_row(rect.centery)
            if self.maze.map.raw_data[r][0] == 'T':
                rect.right = self.maze.rect.right
            else:
                self.rect.center = self.maze.put_in_correct_place(self.rect.centerx,self.rect.centery).center
                return None
        elif rect.x > self.maze.rect.right:
            r = self.maze.get_row(rect.centery)
            c  = self.maze.cols - 1
            if self.maze.map.raw_data[r][c] == 'T':
                rect.left  = self.maze.rect.left
            else:
                self.rect.center = self.maze.put_in_correct_place(self.rect.centerx,self.rect.centery).center
                return None
        elif self.collision_wall(rect):
            self.rect.center = self.maze.put_in_correct_place(self.rect.centerx,self.rect.centery).center
            return None
        return rect


    def get_next(self,state,r_start,c_start): 
        for i in range(4):
            (r,c) = VELOCITES[state]
            row = r_start + r
            col = c_start + c
            if not self.maze.is_out(row,col):
                if self.maze.data[row][col] != WALL:
                    return (state,row,col)
                if self.state == UP:
                    state = LEFT
                elif state == LEFT:
                    state = RIGHT
                elif state == RIGHT:
                    state = DOWN
                else:
                    state = UP              
        return None

    def forecast(self,size):
        if self.state == IDLE:
            return None
        pos = self.get_next(self.state,self.row,self.col)
        ret = pos
        for i in range(size): 
            if pos == None:
                break
            ret = pos
            pos = self.get_next(pos[0],pos[1],pos[2])        
        return ret
    
    def teleportate_to_start(self,dt):
        rect_start = self.get_start_rect()
        dx = rect_start.x - self.rect.x
        dy = rect_start.y - self.rect.y
        speed = self.speed_fast

        if abs(dx) < speed and abs(dy) <speed:
            #self.to_start()
            return False
        else: 
          
            vel_x = 0
            vel_y = 0

            if dx < 0:
                vel_x = -speed
            elif dx > 0:
                vel_x =  speed

            if dy < 0:
                 vel_y = -speed 
            elif dy > 0:
                vel_y =   speed
           
            self.rect.x += vel_x
            self.rect.y += vel_y
        #print(vel_x,vel_y,dx,dy)
        return True

    def update_frame(self, state,is_loop):
        n = len(self.frames[state])
        if self.frame_index >= n: 
            if is_loop:
                self.frame_index = 0
            else:
                return False

        self.image = self.frames[state][self.frame_index]    
       
        if n > 1:
            t = time.time() - self.frame_change_time
            if t > 0.1:
                self.frame_change_time = time.time()
                self.frame_index += 1

        row  = self.maze.get_row(self.rect.centery)
        col  = self.maze.get_col(self.rect.centerx)
        if row != self.row or self.col != col:
            self.row = row
            self.col = col
 
        return True

    def is_last_frame(self):
        return self.frame_index >= len(self.frames[self.state])
    
    def to_start(self):
        rect = self.maze.get_rect(self.start_pos[0],self.start_pos[1])
        self.rect.center = rect.center
        self.row  = self.maze.get_row(self.rect.centery)
        self.col  = self.maze.get_col(self.rect.centerx) 

    def init(self):
        self.frame_index = 0
        self.frame_change_time = time.time()
        self.image = self.frames[self.state][self.frame_index] 
        self.to_start()

    def change_state(self,state):
        if self.state != state:
            self.state = state
            self.frame_index = 0
            self.frame_change_time = time.time()
        else:
            print(f"{self.name} -  change to same status {state}")





