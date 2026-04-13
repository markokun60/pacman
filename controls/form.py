import pygame
import time

class Form:
    DOUBLE_CLICK_TIME = 0.5
    IS_DEBUG = False
    def __int__(self):
        self.left_click_time  = 0
        self.right_click_time = 0
        self.controls = {}

    def handle_controls_events(self,event):
        if event.type == pygame.KEYDOWN:
            for c in self.controls.values():
                if not c.hide and c.key != None and c.func != None:
                    if event.key == c.key:
                        c.func()
                        break
        elif event.type == pygame.MOUSEBUTTONDOWN:
            is_left_mouse = True if event.button == 1 else False
            pos = pygame.mouse.get_pos()   
            for c in self.controls.values():
                if not c.hide:
                    if c.update(True,is_left_mouse,False,pos):
                        break
                        
        elif event.type == pygame.MOUSEBUTTONUP:
            is_left_mouse = False
            is_double     = False
            if event.button == 1: #left click
                is_left_mouse = True
                if time.time() - self.left_click_time < Form.DOUBLE_CLICK_TIME:
                    if Form.IS_DEBUG:
                        print("Left double click detected")
                    is_double = True
                self.left_click_time  = time.time()
                self.right_click_time = 0             
            else: #right click
                if time.time() - self.right_click_time < Form.DOUBLE_CLICK_TIME:
                    if Form.IS_DEBUG:
                        print("Right double click detected")
                    is_double = True
                self.right_click_time = time.time()
                self.left_click_time = 0
         
            pos = pygame.mouse.get_pos()
            for c in self.controls.values():
                if not c.hide:
                    if c.update(False,is_left_mouse,is_double,pos):
                        break
               
        for c in self.controls.values():
            if not c.hide:
                c.handle_event(event)

    def hide_show(self):
        for c in self.controls.values(): 
            c.hide = not c.hide
            c.reset()
            #print(f"{c.name}-{c.hide}")

    def draw(self, surface: pygame.Surface):
        for c in self.controls.values():
            if not c.hide:
                c.draw(surface)


