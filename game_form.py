import os
import pygame

from controls.form       import Form
from controls.button     import Button
from controls.checkbox   import Checkbox
#from controls.checkGroup import CheckGroup
from controls.textBox    import InputBox 
from controls.label      import Label 
from controls.controls   import Control

from settings   import * 
from bonus      import Bonus
from space_bg   import SpaceBG

class MainForm(Form):
    INFO_FONT_SIZE = 18
    BIG_FONT_SIZE  = 24
    TEXT_COLOR = WHITE
    ABOUT = 1
    HELP  = 2

    def __init__(self,game):
        super().__int__()
        self.game = game
        self.info_text_font = pygame.font.SysFont(FONTS, MainForm.INFO_FONT_SIZE,bold=True)
        self.big_text_font  = pygame.font.SysFont(FONTS, MainForm.BIG_FONT_SIZE ,bold=True)
        Control.form = self
        Checkbox.CHECK_CLR = (255,255,255)

        self.create_controls()
        self.mode = 0
        self.txt_player = self.big_text_font.render("Player" ,1,MainForm.TEXT_COLOR)
        self.txt_pacman = self.big_text_font.render("Pac-man",1,MainForm.TEXT_COLOR)
        self.txt_ghosts = self.big_text_font.render("Ghosts" ,1,MainForm.TEXT_COLOR)
        self.txt_fruits = self.big_text_font.render("Fruits" ,1,MainForm.TEXT_COLOR)
        self.bk = SpaceBG(WINDOW_WIDTH,WINDOW_HEIGHT)
        self.set_message('')

    def set_message(self,source):
        txt = source
        if len(source) != 0:
            txt += "\n"
        txt += "Click SPACE to start"
        self.message = self.big_text_font.render(txt,1,MainForm.TEXT_COLOR)

    def create_controls(self):
        
        W_BUTTON = 116
        H_BUTTON = 48
        D_H = 18

        x = W_BUTTON 
        y = H_BUTTON

        imgBack = pygame.image.load(os.path.join(ASSET_FOLDER,IMAGES_FOLDER, 'cancel.png')).convert_alpha()
        btnBack = Button('btnBack',position=(x, y),  size=(W_BUTTON, H_BUTTON),  func=self.back, text='Back',image=imgBack)
        btnBack.hide  = True
        btnBack.hint  = "Back to main menu" 
        btnBack.key   = pygame.K_ESCAPE
      
        imgStart = pygame.image.load(os.path.join(ASSET_FOLDER,IMAGES_FOLDER,'start.png')).convert_alpha()
        btnStart = Button('btnStart',position=(x, y), size=(W_BUTTON, H_BUTTON), func= self.start, text='Start',image = imgStart)
        btnStart.hint  = "Start play the game"
        btnStart.key = pygame.K_SPACE
      
        y += H_BUTTON
        y += D_H
        imgAbout = pygame.image.load(os.path.join(ASSET_FOLDER,IMAGES_FOLDER,  ABOUT_IMAGE)).convert_alpha()
        btnAbout = Button('btnAbout',position=(x, y), size=(W_BUTTON, H_BUTTON), func=self.about, text='About',image=imgAbout)
        btnAbout.hint = "Show about information"
       
        y += H_BUTTON
        y += D_H
        imgHelp  = pygame.image.load(os.path.join(ASSET_FOLDER,IMAGES_FOLDER,"help.png")).convert_alpha()
        btnHelp  = Button('btnHelp',position=(x, y), size=(W_BUTTON, H_BUTTON), func=self.help, text='Help',image=imgHelp)
        btnHelp.hint  = "Show help information"
  
        y += H_BUTTON
        y += D_H
        imgExit  = pygame.image.load(os.path.join(ASSET_FOLDER,IMAGES_FOLDER,'exit.png')).convert_alpha()
        btnExit  = Button('btnExit',position=(x, y), size=(W_BUTTON, H_BUTTON), func=self.exit_game, text='Exit',image=imgExit)
        btnExit.hint  = "Exit the game"

        x -= W_BUTTON // 2

        y += H_BUTTON
        y += D_H
        self.chk_sound = Checkbox('chkSound',(x,y),"Sound",self.game.sound_manager.is_on)
        self.chk_sound.func = self.sound
        #self.chk_sound.hide = True
     
        y += 20

        self.label = Label('lblName',(x,y),"Your name:")
        self.txtName = InputBox('txtName',x + self.label.get_width() + 10,y,80,18,self.game.user_name)
        self.txtName.func = self.set_user_name

    def back(self):
        self.hide_show()
        self.mode = 0

    def start(self):
        self.game.start_play()


    def about(self):
        self.mode = MainForm.ABOUT
        self.hide_show()

    def help(self):
        self.mode = MainForm.HELP
        self.hide_show()

    def exit_game(self):
        self.game.exit_game()

    def sound(self,source):
        self.game.sound_manager.is_on = self.chk_sound.checked

    def set_user_name(self,un):
        self.game.user_name = un

    def draw_text(self,surface:pygame.Surface,source:str,y:int = -1):
        text_surf = self.info_text_font.render(source,1,MainForm.TEXT_COLOR) 
        x =  (WINDOW_WIDTH - text_surf.get_width ())//2
        if y < 0:
            y = (WINDOW_HEIGHT - text_surf.get_height())/2
        surface.blit(text_surf,(x,y))
        return y + text_surf.get_height()
    
    def draw_about(self,surface:pygame.Surface):
        summary = self.game.summary
        source= f"""

{APP_NAME}
Version: {VERSION}
Made By: {AUTHOR}

Statistics
-------------
Total games: {summary.total_games}
High  level: {summary.highest_level}
Hight score: {summary.highest_score}
Avg   Level: {round(summary.avg_score,2)}
Avg   score: {round(summary.avg_score,2)}
"""     
        return self.draw_text(surface,source)  
    
    def draw_help(self,surface:pygame.Surface):
        source= f"""

The primary goal of Pac-Man is to clear 
the maze of all dots 
while avoiding ghosts, with the added objective of 
achieving the highest score possible.

-------Game navigation ------
ESC        - Pause
Left  or A - Move left
Right or D - Move right
Up    or W - Move Up
Down  or S - Move Down
"""     
        return self.draw_text(surface,source)  
 
    def draw_game_info(self,surface:pygame.Surface):
        DY = 8
        y = 48
        x = WINDOW_WIDTH // 2

        surface.blit(self.txt_player,(x,y))
        y += MainForm.BIG_FONT_SIZE
        y += DY+4

        img = self.game.player.get_default_image()
        surface.blit(img,(x,y))
        txt =self.info_text_font.render("pac-man",1,(255,255,255))
        surface.blit(txt,(x+ img.get_width()+4,y))

        y += img.get_height()
        y += DY

        surface.blit(self.txt_ghosts,(x,y))
        y += MainForm.BIG_FONT_SIZE
        y += DY+4

        for g in self.game.ghosts:
            img = g.get_default_image()
            surface.blit(img,(x,y))
            txt =self.info_text_font.render(g.get_ghost_name(),1,(255,255,255))

            surface.blit(txt,(x+ img.get_width()+4,y))
            y += img.get_height()
            y += DY


        surface.blit(self.txt_fruits,(x,y))
        y += MainForm.BIG_FONT_SIZE
        y += DY+4
        for fruit in Bonus.FRUITS.values():
            img = fruit[Bonus.KEY_IMAGE]
            surface.blit(img,(x,y))
            txt =self.info_text_font.render(fruit[Bonus.KEY_NAME],1,(255,255,255))
            surface.blit(txt,(x+ img.get_width()+4,y))

            txt =self.info_text_font.render(str(fruit[Bonus.KEY_SCORE]),1,(255,255,255))
            surface.blit(txt,(x+ img.get_width()+120,y))

            y += img.get_height()
            y += DY
      

    def draw(self,surface:pygame.Surface):
        surface.blit(self.bk.image,(0,0))
        if self.mode == MainForm.ABOUT:
            self.draw_about(surface)
        elif self.mode == MainForm.HELP:
            self.draw_help(surface)
        else:
            self.draw_game_info(surface)

            if self.message != None:
                x =  (WINDOW_WIDTH - self.message.get_width())//2 
                y = WINDOW_HEIGHT  - self.message.get_height()
                surface.blit(self.message,(x,y))
        super().draw(surface)


        




