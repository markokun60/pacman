import os
import pygame
import random
import time

from settings    import * 
from maze        import Maze 
from maze_entity import MazeEntity
from ghost       import Ghost
from score       import Score

class Player(MazeEntity):
    
    STATES = {LEFT, RIGHT, UP, DOWN,POWER_UP,IDLE,DEAD}

    def __init__(self, groups,maze,ghosts):
        super().__init__(PLAYER_FOLDER,groups,maze,self.STATES,"pacman")      
        self.start_pos = self.maze.player_start 
        self.power_up_started = None
        self.ghosts = ghosts
        self.is_in_teleportation = False
        self.speed += 1
        self.lives_gained = 0
       
    
    def get_default_image(self):
        return  self.frames[RIGHT][1]    

    def input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.state = RIGHT
        elif keys[pygame.K_LEFT]:
            self.state = LEFT
        elif keys[pygame.K_UP]:
            self.state = UP
        elif keys[pygame.K_DOWN]:
            self.state = DOWN
        else:
            self.state = IDLE
            return False
        return True
            
    def reset(self): 
        self.state = IDLE
        self.init()
        self.distance  = self.maze.distance_from(self.row,self.col)
        self.is_in_teleportation = False
        self.power_up_started = None
        self.get_distances()
        self.eaten_ghosts = 0
        self.total_eaten_pallets = 0
        self.lives_gained = 0
        
    def get_distances(self):   
        self.distance  = self.maze.distance_from(self.row,self.col)
        pos = self.forecast(4)
        if pos == None:
            self.distance_4 = self.distance
        else:
            (state,row,col) = pos
            self.distance_4 = self.maze.distance_from(row,col)

    def collision_ghost(self):
        for ghost in self.ghosts:
            if not ghost.is_eaten():
                if self.rect.colliderect(ghost):
                    print(f'Player meet ghost: {ghost.get_ghost_name()}, power is {self.is_power_up()}, # eaten {self.eaten_ghosts}, {self.state} ')
                    self.meet_ghost(ghost)
                    return True
        return False

    def collision_gate(self,rect):
        for gate in self.maze.gates:
            rect_gate = self.maze.get_rect(gate[0],gate[1])
            if rect.colliderect(rect_gate):
                #
                #print(rect,block)
                return True
        return False

    def meet_ghost(self,ghost):
        if not self.is_power_up():
            print('Player is dead')
            self.sound_manger.play_sound(SND_DEATH_1)
            self.change_state(DEAD)
            
            # player is dead - stop ghosts
            for g in self.ghosts:
                if not g.is_eaten():
                    g.stopped = True
        else: 
            ghost.set_eaten()
            self.sound_manger.play_sound(SND_EAT_GHOST)
            value = EAT_GHOST_SCORES[self.eaten_ghosts]
            self.score += value
            Score((self.maze.all_sprites, self.maze.score_sprites),(self.rect.centerx,self.rect.bottom),value)
            self.eaten_ghosts += 1
     
    def increase_score(self,value):
        self.score += value        
        # Add a life every 10000 points
        if int(self.score / 10000) > self.lives_gained:
            self.lives_gained += 1
            self.lives += 1

    def is_power_up(self):
       return False if self.power_up_started == None else True

    def eat_dot(self):
        total_pallets = len(self.maze.dots)
        colllided_sprites = pygame.sprite.spritecollide(self,self.maze.dots,True,pygame.sprite.collide_mask)
        if colllided_sprites:
            total_eaten = len(colllided_sprites)
            self.total_eaten_pallets += total_eaten

            i = self.total_eaten_pallets % len(self.sound_manger.munch)
            self.sound_manger.play_sound(self.sound_manger.munch[i])

            print(f'You eat palllet {self.total_eaten_pallets} / {total_pallets}')
            self.increase_score(10 * total_eaten)
            return True
        return False

    def eat_power_up(self):
        colllided_sprites = pygame.sprite.spritecollide(self,self.maze.powert_ups,True,pygame.sprite.collide_mask)
        if colllided_sprites:
            self.sound_manger.play_sound(SND_EAT_POWER_UP)
            self.power_up(SCARE)
            self.increase_score(50)
            print('You eat power up')
            return True
        return False

    def check_bonus(self,bonus):
        if self.state != DEAD:
            if self.rect.colliderect(bonus.rect):
                self.increase_score(bonus.score)
                bonus.activate(False) 
                Score((self.maze.all_sprites, self.maze.score_sprites),(self.rect.centerx,self.rect.bottom),bonus.score)

                return True
        return False

    def move(self, dt):
        dt = 1
        if self.is_in_teleportation:
            if not self.teleportate_to_start(dt):
                self.maze.reset_postions_for_all()
            return True

        rect = self.move_next()
        if rect == None:
            return False
        elif self.collision_gate(rect):
            self.state = IDLE
            return False
        self.rect = rect
        return True

    def power_up(self,turn_on):
        self.frame_index = 0
        if turn_on:
            self.eaten_ghosts = 0
            self.power_up_started = time.time()
            Ghost.scare_started   = self.power_up_started
            for  ghost in self.ghosts:
                ghost.power_up(SCARE)
        else:
            self.power_up_started = None
            for  ghost in self.ghosts:
                if not ghost.is_eaten():
                    ghost.power_up(CHASE)
        
    def update(self, dt):
        state = self.state
        if self.state != DEAD:
            #if self.input():

            if self.move(dt):
                if not self.eat_dot():
                    if self.eat_power_up():
                        self.power_up(True)
            
            if  self.is_power_up():
                dt = time.time() - self.power_up_started
                if dt > MAX_POWER_UP_TIME:
                    print('Player no more power')
                    self.power_up(False)
                #print(dt)

            if  self.power_up_started  == None:
                state = self.state
            else:
                state = POWER_UP

            self.collision_ghost()
        
        if self.state == DEAD:
            self.update_frame(self.state,False)

        elif self.update_frame(state,True):
            self.get_distances()








