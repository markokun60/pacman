import pygame
import time
from typing     import Tuple
from settings   import * 
from game_form  import Form


class Control:
    IS_DEBUG = True

    DAY_MODE  :Final[int] = 0
    NIGHT_MODE:Final[int] = 1

    KEY_HINT :Final[str]= "hint"
    KEY_TEXT :Final[str]= "text"
    KEY_BK   :Final[str]= "bk"
    KEY_CHECK:Final[str]= "check"

    LABEL    :Final[int]= 0
    BUTTON   :Final[int]= 1
    CHECKBOX :Final[int]= 2
    TEXTBOX  :Final[int]= 3

    #FONT = "Segoe Print"
    FONT = 'Arial'

    MODES = {
        DAY_MODE:{
            KEY_HINT :(0,0,255),
            KEY_TEXT :(0,0, 0),
            KEY_BK   :(255,255,255),
            KEY_CHECK:(0,0,0)
        },
        NIGHT_MODE:{
            KEY_HINT :(255,255,127),
            KEY_TEXT :(255,255, 255),
            KEY_BK   :(0,0,0),
            KEY_CHECK:(255,255,255)
        }
    }
    mode  = NIGHT_MODE
    
    BK       = MODES[mode][KEY_BK]
    CLR_HINT = MODES[mode][KEY_HINT]
    CLR_TEXT = MODES[mode][KEY_TEXT]
    CLR_CHECK= MODES[mode][KEY_CHECK]

    CLR_INACTIVE = (64,64,64)
    FONT_SIZE   = 16
    controls    = []
    form        = None
  

    def __init__(self,name,controlType,font_name = FONT,font_size= FONT_SIZE,func = None,text = '',clr_text = None,hint_clr=None):
       # self.value: float = 0.0
        self.name = text if name == '' else name
        self.hide = False
        self.type = controlType
        self.font_name= Control.FONT if font_name == None else font_name
        self.font_size= font_size  
        self.func = func
        self.font = pygame.font.SysFont(self.font_name, self.font_size) 
        self.key    = None

        self.text = text 
        self.color_text = Control.CLR_TEXT if  clr_text == None else clr_text

        self.txt_surf = self.font.render(self.text, 1, self.color_text)
        
        #hints
        self.show_hint = True
        self.hint     = ''
        self.hint_surf= None
        if hint_clr == None:
            self.hint_clr = self.CLR_HINT
        else:
            self.hint_clr = hint_clr

        if Control.form != None:
            Control.form.controls[self.name] = self
        Control.controls.append(self)
    
    def set_hint(self,hint):
        self.hnt = hint
        if  self.hint_surf == None:
            font_size =  self.font_size - 2
            font_hint = pygame.font.SysFont(self.font_name,font_size)
            self.hint_surf = font_hint.render(self.hint, 1,  self.hint_clr)
        else:
            self.hint_surf = font_hint.render(self.hint, 1, self.hint_clr)

    def draw_hint(self,screen,x,y):
        if len(self.hint) > 0 :
            if self.hint_surf == None:
                self.set_hint(self.hint)
            #print(f"hint:{self.rect}")
            screen.blit(self.hint_surf, (x,y))

    def reset(self):
        pass

    def move(self, position: Tuple[float, float]):
        pass  # controls can optionally overwrite this default move() method

    def update(self, mousedown: bool, is_left_mouse:bool, is_double_click:bool, position: Tuple[float, float]):
        return False  # controls can optionally overwrite this default update() method

    def draw(self, surface: pygame.Surface):
        raise Exception("All controls need to implement a draw() method")

    def handle_event(self, event):
        return False

    def call_back(self, *args):
        if self.func != None:
            if self.func:
                return self.func(*args)

def set_contols_mode(mode):
    Control.mode = mode
    mode_values = Control.MODES[mode]
    Control.CLR_HINT = mode_values[Control.KEY_HINT]
    Control.CLR_TEXT = mode_values[Control.KEY_TEXT]
    Control.BK       = mode_values[Control.KEY_BK]
    Control.CLR_CHECK= mode_values[Control.KEY_CHECK]
