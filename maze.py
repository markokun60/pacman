from calendar import c
import pygame
import math
from settings  import * 
from dot       import Dot 
from map       import Map 
from power_dot import PowerDot 

class Maze(): 
    def __init__(self,all_sprites,dots,powert_ups,score_sprites):
  
        self.cell_size = CELL_SIZE
        
        self.line_size    = 3

        self.clr_empty = BG_COLOR
        self.clr_line  = (0,0,255)
        self.clr_gate  = (255,255,255)
     
        self.all_sprites  = all_sprites
        self.dots         = dots
        self.powert_ups   = powert_ups
        self.score_sprites= score_sprites
      
        self.blocks    = []
        self.gates     = []
        self.player    = None
        self.ghosts_start = {}

        self.load_maze()
   
        self.new_level()
        self._draw()

    def is_out(self,r,c):
        if c < 0:
            return True
        if r < 0:
            return True
        
        if c >= self.cols:
            return True
        
        if r >= self.rows:
            return True
        
        return False
        
    def is_ghost_home(self,row,col):
        for gs in self.ghosts_start.keys():
            (r,c) = self.ghosts_start[gs]
            if row == r and c == col:
                return True
        return False

    def set_sizes(self):
        self.width = self.cell_size * self.cols
        self.height= self.cell_size * self.rows
        self.xLeft = (WINDOW_WIDTH  - self.width)// 2
        self.yTop  = TOP_EDGE

        self.image = pygame.Surface((self.width,self.height))
        self.rect  = self.image.get_frect(topleft = ( self.xLeft,self.yTop))

        #print(f"{self.cols}x{self.rows}") 

    def reset_postions_for_all(self):
        self.player.reset()
        for g in self.ghosts:
            g.reset()

    def new_level(self):
         
        for d in self.dots:
            d.kill()
        for d in self.powert_ups:
            d.kill()

        self.dots.empty()
        self.powert_ups.empty()

        for row in  range(self.rows):
            y  = self.yTop + self.cell_size * row + self.cell_size // 2
            for col in range(self.cols):
                x = self.xLeft + self.cell_size * col + self.cell_size // 2
                d = self.data[row][col]
                if d == DOT:
                    Dot((self.all_sprites,self.dots),(x,y))
                elif d == BIG_DOT:   
                    PowerDot((self.all_sprites,self.powert_ups),(x,y))
        #self.print()

    def get_rect(self,row,col):
        x  = self.cell_size * col + self.xLeft
        y  = self.cell_size * row + self.yTop
        return pygame.FRect(x,y,self.cell_size,self.cell_size)
    
    def is_in_tile(self,rect):
        row = self.get_row(rect.centery)
        col = self.get_col(rect.centerx)
        r = self.get_rect(row,col)
        return r.centerx == rect.centerx and r.centery == rect.centery

    def get_row(self,y):
        r = (y - self.yTop) // self.cell_size
        return int(r)

    def get_col(self,x):
        c = (x - self.xLeft) // self.cell_size
        return int(c)

    def put_in_correct_place(self,x,y):
        r = self.get_row(y)
        c = self.get_col(x)
        return self.get_rect(r,c)

    def pos_for_row_col(self,row,col):
        x = self.xLeft + col * self.cell_size
        y = self.yTop  + row * self.cell_size
        return (x,y)

    def distance_from(self,r_start,c_start):
        data =  [[0 for x in range(self.cols)] for y in range(self.rows)]
        for row in  range(self.rows):
            for col in range(self.cols): 
                data[row][col] = 9999
        if  self.is_out(r_start,c_start):
            return data
        self.distance(data,r_start,c_start,0) 
        #self.print_distance(data)
        return data

    def distance(self,data, r_start,c_start,value):
        data[r_start][c_start] = value
        value +=1
        for (row,col) in [(-1,0),(1,0),(0,-1),(0,1)]:            
            r = r_start + row
            c = c_start + col
            if not self.is_out(r,c): 
                if not self.data[r][c]== WALL: 
                    if data[r][c] > value:
                        self.distance(data,r,c,value)

    def print_distance(self,data):
        #print(player.row,player.col)
        for col in range(self.cols):
            print(col%10,end='')
        print('')
        print('---------------')
        for row in  range(self.rows):
            if row < 10:
                print (' ',end = '')
            print(row,end=':')

            for col in range(self.cols):
                #print (self.data[row][col],end='>') 
                d = data[row][col]

                if d == 9999:
                    print('..',end='')
                else:
                    if d < 10:
                        print(' ',end='')
                    print(d, end='') 
               
            print('')

    def _draw(self):
        self.image.fill(self.clr_empty)
        self.map.draw_wall(self.image)

    def draw_to_screen(self,screen):
        screen.blit(self.image,(self.xLeft,self.yTop))
     
    def draw_grid(self,screen):
        color = (255,255,255)
        line_size = 2
        y = self.yTop
        for r in range(self.rows):
            pygame.draw.line(screen,color,(self.rect.left,y),(self.rect.right,y),line_size)
            y += self.cell_size
        x = self.xLeft
        for c in range(self.cols):
            pygame.draw.line(screen,color,(x,self.rect.top),(x,self.rect.bottom),line_size)
            x += self.cell_size
          
    def load_maze(self):
        self.map  = Map("level.txt")
        self.data = self.map.data
        self.rows = self.map.rows
        self.cols = self.map.cols
        for r in range(self.rows):
            for c in range(self.cols):
                d = self.map.raw_data[r][c]
                if d == GHOST_BLINKY:
                    self.ghosts_start[BLINKY] = (r,c)
                elif d == GHOST_PINKY:
                    self.ghosts_start[PINKY] = (r,c)
                elif d == GHOST_INKY:
                    self.ghosts_start[INKY] = (r,c)
                elif d == GHOST_CLYDE:
                    self.ghosts_start[CLYDE] = (r,c)
                elif d == PACMAN:
                    self.player_start = (r,c)
                elif d == BONUS:
                    self.bonus_pos = (r,c)
                elif d == GATE:
                    self.gates.append((r,c))

        self.generate_corners_data()
        self.set_sizes()

        for row in  range(self.rows):
            for col in range(self.cols):
                d = self.data[row][col]
                if d == WALL:  
                    self.blocks.append(self.get_rect(row,col))

    def generate_corners_data(self):
        self.distance_corner = {}
        self.distance_corner[LEFT_TOP]    = self.find_left_top_corner()
        self.distance_corner[RIGHT_TOP]   = self.find_right_top_corner()
        self.distance_corner[LEFT_BOTTOM] = self.find_left_bottom_corner()
        self.distance_corner[RIGHT_BOTTOM]= self.find_right_bottom_corner()

    def find_left_top_corner(self):
        for row in  range(self.rows):
            for col in range(self.cols):
                v = self.data[row][col]
                if self.data[row][col] == DOT:
                    #print(f'left top corner: {row}x{col}')
                    return (row,col)

    def find_right_top_corner(self):
        for row in  range(self.rows):
            for col in range(self.cols-1,0,-1):
                if self.data[row][col] == DOT:
                    #print(f'right top corner: {row}x{col}')
                    return (row,col)

    def find_left_bottom_corner(self):
        for row in  range(self.rows-1,0,-1):
            for col in range(self.cols):
                if self.data[row][col] == DOT:
                    #print(f'left bottom corner: {row}x{col}')
                    return (row,col)

    def find_right_bottom_corner(self):
        for row in  range(self.rows-1,0,-1):
            for col in range(self.cols-1,0,-1):
                if self.data[row][col] == DOT:
                    #print(f'right bottom corner: {row}x{col}')
                    return (row,col)  
    
           