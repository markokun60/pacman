import random
import pygame
import os
import time
import math

from settings    import * 
from maze_entity import MazeEntity

class Ghost(MazeEntity):
    STATES = [LEFT, RIGHT, UP, DOWN]

    scare_started = None
    is_weak_power = False
    player = None
    powerup_frames      =  {LEFT: [], RIGHT: [], UP: [], DOWN: []}
    powerup_frames_down =  {LEFT: [], RIGHT: [], UP: [], DOWN: []}
    dead_frames         =  {LEFT: [], RIGHT: [], UP: [], DOWN: []}

    def __init__(self, name, groups,maze, scatter_target):
        super().__init__(os.path.join(GHOSTS_FOLDER,name),groups,maze,Ghost.STATES,name)
        self.mode = CHASE
        self.chase_frames = self.frames
        self.reset_level()
        self.report_level = 0 
        self.scatter_target = scatter_target
        self.forbidden = None
        self.stopped   = False
      
    def get_ghost_name(self):
        return GHOST_NAMES[self.name]

    def reset_level(self):
        self.start_pos = self.maze.ghosts_start[self.name]
        self.reset()
        
    def reset(self): 
        self.state   = UP
        self.frames  = self.chase_frames 
        self.init() 
        self.stopped = False
        self.mode    = CHASE 
        self.start_mode_time = time.time()
    
    def set_eaten(self):
        self.frames = self.dead_frames
        self.mode = EATEN
        self.frame_index = 0
        self.image = self.frames[self.state][0]
       
    def is_eaten(self):
        return self.mode == EATEN

    def power_up(self,mode):
        self.mode = mode
        if mode == CHASE or mode == SCATTER:
            self.frames = self.chase_frames 
            self.speed  = self.speed_normal
        else:
            self.is_weak_power = False
            self.frames = Ghost.powerup_frames
            self.speed = self.speed_slow

        self.state = REVERSE[self.state]      
        self.frame_index = 0
        self.image = self.frames[self.state][0]

    def check_power_down(self):
        if self.mode == SCARE and not self.is_weak_power:
                t = time.time() - self.scare_started
                if t > MAX_POWER_UP_WEAK_TIME:
                    self.is_weak_power = True
                    self.frame_index = 0
                    self.frames = self.powerup_frames_down
                    self.image  = self.frames[self.state][0]

    def collision_ghosts(self,rect):
        for g in self.ghosts:
            if not g.is_eaten():
                if rect.colliderect(g.rect):
                    #if self.name == BLINKY:
                    #    print(g.name,rect,g.rect)
                    return True
        return False

    def collision_forbidden(self,rect):
        if self.forbidden != None and self.maze.is_ghost_home(self.row,self.col):
            (r,c) = self.forbidden
            f_rect = self.maze.get_rect(r,c)
            #print('Forbidden- check',self.get_ghost_name(),self.row,self.col,r,c)
            if rect.colliderect(f_rect):
                return True
        return False    
  
    def get_moves(self,forbidden_state):
        moves = {}
        for st in [LEFT,RIGHT,UP,DOWN]:
            if st != forbidden_state:
                (dr,dc) = VELOCITES[st]  
                r = self.row + dr
                c = self.col + dc
                if not self.maze.is_out(r,c): 
                    if self.maze.data[r][c] == GATE:
                        if self.maze.is_ghost_home(self.row,self.col):
                            moves.clear()
                            moves[st] = (r,c)
                            return moves
                    elif self.maze.data[r][c] != WALL:
                        rect = self.maze.get_rect(r,c)
                        if not self.collision_ghosts(rect):
                            moves[st] = (r,c)

        return moves

    def get_direction(self,forbidden_state): 
        state = self.state
        v = 0 if self.mode == SCARE else 1000

        moves = self.get_moves(forbidden_state)
        if self.report_level > 0:
            print(f'{self.get_ghost_name()}  Total moves: {len(moves)} , {self.state}')
        
        for st in moves.keys(): 
            (r,c) = moves[st]
            f = self.get_distance(r,c)

            if self.player.is_power_up():
                if f > v:
                    v = f
                    state = st
            elif f < v:
                v = f
                state = st

            if self.report_level > 1:
                print(f'{self.get_ghost_name()} {r-c},{state},{v}')

        if self.report_level > 0:
            print(f'{self.get_ghost_name()} {state},{v}')
        self.state = state 
        return v
  
    def get_distance(self,r,c):
        mode = self.select_mode()
        if mode == SCATTER:
            (row,col) = self.maze.distance_corner[self.scatter_target]
        else:
            (row,col) = self.get_chase_target()
        return get_distance(r,c,row,col)

       #if mode == SCATTER:
       #    distances = self.maze.distance_corner[self.scatter_target]
       #    return distances[r][c]
       #elif mode == CHASE4:
       #    return self.player.distance_4[r][c]
       #else:
       #     return self.player.distance[r][c]


    def move(self, dt):
        rect = self.move_next()
        if rect == None:
            return False

        if self.collision_ghosts(rect):
            return False

        if self.collision_forbidden(rect):
            return False
        
        self.rect = rect
        #if self.player.state != DEAD:
        #    if self.rect.colliderect(self.player.rect):
        #        print(f'{self.get_ghost_name()} meet player')
        #        self.player.meet_ghost(self) 

        return True

    def select_mode(self):
        return self.mode


    def get_chase_target(self):
        return (self.player.row,self.player.col)

    def update(self, dt):  
        if not self.stopped: 
            if self.is_eaten():
                if not self.teleportate_to_start(dt):
                    self.reset()
                   # if self.player.is_power_up():
                   #     self.power_up(SCARE)
                   # else:
                   #     self.power_up(CHASE)
                    self.sound_manger.play_sound(SND_BACK_TO_HOME)
            elif not self.move(dt): 
                self.rect.center = self.maze.put_in_correct_place(self.rect.centerx,self.rect.centery).center
                self.get_direction(self.state)
            else: 
                if self.maze.is_in_tile(self.rect):
                    self.get_direction(REVERSE[self.state])
                self.check_power_down()
        self.update_frame(self.state,True)
   
# Blinky is the most aggressive ghost. In Chase mode, he directly targets Pac-Man’s current position,
# following the shortest path possible. As the game progresses and more dots are eaten, 
# Blinky enters the "Cruise Elroy" phase, increasing his speed to catch Pac-Man more effectively. 

class Blinky(Ghost):
    #scatter :top-right 1
    def __init__(self,groups,maze):
        super().__init__(BLINKY,groups,maze,RIGHT_TOP)

#Pinky attempts to ambush Pac-Man by targeting a tile four spaces ahead of Pac-Man’s current direction. 
#This predictive movement allows her to cut off Pac-Man rather than follow him directly. 
#In Scatter mode, she moves to the top-left corner of the maze. 

class Pinky(Ghost):
     #scatter: top-lef
    def __init__(self,groups,maze):
        super().__init__(PINKY,groups,maze,LEFT_TOP)
        #self.report_level = 1


    def select_mode(self):
        if self.mode == CHASE:
            return CHASE4
        return self.mode

       
    def get_chase_target(self):
        """
        Pinky will go 4 tiles from pacman, depending its direction
        """
        if self.player.state == LEFT:
            ambush_x = self.player.col - 4
            ambush_y = self.player.row
        elif self.player.state == RIGHT:
            ambush_x = self.player.col + 4
            ambush_y = self.player.row
        elif self.player.state == DOWN:
            ambush_x = self.player.col
            ambush_y = self.player.row + 4
        else:
            ambush_x = self.player.row - 4
            ambush_y = self.player.col
    
        return (ambush_x, ambush_y)  

# Inky’s behavior is the most complex and unpredictable. 
# His target tile is determined by a combination of Pac-Man’s position and Blinky’s location, 
# making him capable of ambushing Pac-Man in coordination with the other ghosts. 
# Inky can appear to move randomly but is strategically dangerous when Blinky is nearby. 

class Inky(Ghost):
    #scatter: bottom-right
    def __init__(self,groups,maze,blinky):
        super().__init__(INKY,groups,maze,RIGHT_BOTTOM)
        self.blinky = blinky

    def get_chase_target(self):
        """
        Inky will go to the opposite position 
        between Blinky and two tiles from pacman
        """
        if self.player.state == LEFT:
            ambush_x = self.player.col - 2
            ambush_y = self.player.row
        elif self.player.state == RIGHT:
            ambush_x = self.player.col + 2
            ambush_y = self.player.row
        elif self.player.state == DOWN:
            ambush_x = self.player.col
            ambush_y = self.player.row + 2
        else:
            ambush_x = self.player.col
            ambush_y = self.player.row - 2

        # Then, opposite direction from blinky (red) to this point
        ambush_x = ambush_x + ( self.blinky.col - ambush_x )
        ambush_y = ambush_y + ( self.blinky.row - ambush_y )

        return  (ambush_x, ambush_y)
        
#
# Clyde alternates between chasing Pac-Man and retreating to his Scatter corner. 
# When far from Pac-Man, he moves toward him, but when he gets too close, he turns away and heads toward the lower-left corner.
# This creates a semi-random movement pattern that is less aggressive than the other ghosts
class Clyde(Ghost):
    def __init__(self,groups, maze):
        super().__init__(CLYDE,groups,maze,LEFT_BOTTOM)
        self.forbidden = self.maze.ghosts_start[PINKY]

    def select_mode(self):
        v = get_distance(self.row,self.col,self.player.row,self.player.col)
        if self.mode == CHASE:
            if v < 4:
                return SCATTER
        return self.mode

def load_power_up_images():

    for state in Ghost.powerup_frames.keys():
        for folder_path, sub_folders, file_names in os.walk(os.path.join(ASSET_FOLDER, GHOSTS_FOLDER, POWER_UP,state)):
            if file_names:            
                for file_name in sorted(file_names, key= lambda name: int(name.split('.')[0])):
                    full_path = os.path.join(folder_path, file_name)
                    surf = pygame.image.load(full_path).convert_alpha()
                    if surf.get_height() != IMAGE_SIZE or surf.get_height() != IMAGE_SIZE:
                        surf = pygame.transform.scale(surf,(IMAGE_SIZE,IMAGE_SIZE))
                    Ghost.powerup_frames[state].append(surf) 

    for folder_path, sub_folders, file_names in os.walk(os.path.join(ASSET_FOLDER, GHOSTS_FOLDER, POWER_DN)):
        if file_names:            
            for file_name in sorted(file_names, key= lambda name: int(name.split('.')[0])):
                full_path = os.path.join(folder_path, file_name)
                surf = pygame.image.load(full_path).convert_alpha()
                if surf.get_height() != IMAGE_SIZE or surf.get_height() != IMAGE_SIZE:
                    surf = pygame.transform.scale(surf,(IMAGE_SIZE,IMAGE_SIZE))
                for state in Ghost.powerup_frames.keys():
                    Ghost.powerup_frames_down[
                        state].append(surf)
  
def load_dead_images():
    for state in Ghost.dead_frames.keys():
        for folder_path, sub_folders, file_names in os.walk(os.path.join(ASSET_FOLDER, GHOSTS_FOLDER, DEAD,state)):
            if file_names:            
                for file_name in sorted(file_names, key= lambda name: int(name.split('.')[0])):
                    full_path = os.path.join(folder_path, file_name)
                    surf = pygame.image.load(full_path).convert_alpha()
                    if surf.get_height() != IMAGE_SIZE or surf.get_height() != IMAGE_SIZE:
                        surf = pygame.transform.scale(surf,(IMAGE_SIZE,IMAGE_SIZE))
                    Ghost.dead_frames[state].append(surf) 

def get_distance(r0,c0,r1,c1):
    dist_x = abs(r0 - r1)
    dist_y = abs(c0 - c1)
    distance = math.sqrt((dist_x**2 + dist_y**2))
    return distance 
 


