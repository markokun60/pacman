import pygame
import os
from settings import *

class Map:

    CH_IMG = {
        HOR_LINE     :32,
        VERT_LINE    :33,
        VERT_LINE_DL :50,
        VERT_LINE_DR :51,
        HOR_LINE_DU  :48, 
        HOR_LINE_DB  :49, 
        GATE         :17 
    }

    def __init__(self,file_name):
        self.file_name = file_name
        self.raw_data = []
        self.cols = 0
        self.rows = 0
        self._read()
        self._load_images()
        self._parse()
        self.print()
    
    def _load_images(self): 
        img_folder =  os.path.join(ASSET_FOLDER,IMAGES_FOLDER,"wall")
        self.walls = dict()
        for r in range(self.rows):
            for c in range(self.cols):
                d = self.raw_data[r][c]
                if d not in self.walls:
                    x = d
                    if d in self.CH_IMG:
                        x = self.CH_IMG[d]

                    png = os.path.join(img_folder,f'{x}.png')
                    if os.path.exists(png):
                        self.walls[d] = pygame.image.load(png).convert_alpha()
                    #else:
                    #    print('Invalid code: '+ png)


    def _read(self):
        fp = os.path.join(ASSET_FOLDER,"levels",self.file_name)
        sep = ','
        lines = []
        with open(fp, "r") as file:
            for line in file:  
                line = line.strip()
                i = line.find(':')
                if i > 0:
                    i += 1
                    line = line[i:].strip()

                chars = list(line)               
                line_data = ''
                is_sep = False
                col    = 0
                for ch in chars:
                    if ch == '#':
                        break
                    elif ch != ',' and ch != ' ':
                        line_data += ch  
                        is_sep = False
                    elif not is_sep:
                        line_data += sep
                        is_sep = True
                        col += 1
                        
                if col > 0:
                    col += 1
                    self.rows += 1
                    if self.cols < col:
                        self.cols = col

                    words = line_data.split(sep)
                    lines.append(words)

        print(f'rows={self.rows}, cols={self.cols}')                  
        self.raw_data =  [[0 for x in range(self.cols)] for y in range(self.rows)]
        self.data     =  [[0 for x in range(self.cols)] for y in range(self.rows)]

        r = 0
        for line in lines:
            c = 0
            for d in line:
                self.raw_data[r][c] = d
                c += 1
            r += 1
 
    def _parse(self):
        for row in  range(self.rows):
            for col in range(self.cols):
                d = self.raw_data[row][col]
                if d == GATE: 
                    self.data[row][col] = d
                elif d in self.walls:
                    self.data[row][col] = WALL
                else:
                    self.data[row][col] = d

    def print(self):
        for row in  range(self.rows):
            for col in range(self.cols):
                d = str(self.data[row][col])
                if len(d) == 1:
                    d += ' '
                
                print(d,end=' ')         
            print('')

    def draw_wall(self, surface):
        """
        Display the map
        """
        for y in range(self.rows):
            for x in range(self.cols):
                d = self.raw_data[y][x]
                if d in self.walls:
                    surface.blit(self.walls[d], (x*CELL_SIZE, y*CELL_SIZE))
           


