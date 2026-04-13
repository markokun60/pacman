import pygame
import random
import sys
import configparser

from settings       import * 
from maze           import Maze
from player         import Player
from ghost          import * 
from bonus          import Bonus
from score          import Score,load_score_images
from maze_entity    import MazeEntity
from sound_manager  import SoundManager
from power_dot      import load_power_dot_images
from  summary       import  GameSummary
from game_form      import  MainForm
from lib            import * 


class Game:
    NOTHING      = 0
    RESTART_GAME = 1
    NEW_LEVEL    = 2
    LOST_LIFE    = 3

    MSG_END_GAME = "Game is over"

    def __init__(self):

        pygame.init()
        pygame.font.init()
        pygame.mixer.init()

        ASSET_FOLDER = get_resource_path()
        self.sound_manager = SoundManager()
        MazeEntity.sound_manger = self.sound_manager
        #
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Pac-Man')

        icon = pygame.image.load(os.path.join(ASSET_FOLDER,IMAGES_FOLDER,ABOUT_IMAGE))
        pygame.display.set_icon(icon)
        
        self.bonus = None
        self.color_text = (255,255,255)
        self.font = pygame.font.SysFont("Arial", CELL_SIZE)
        #
        # Sprites
        #
        self.all_sprites    = pygame.sprite.Group()
        self.dots           = pygame.sprite.Group()
        self.powert_ups     = pygame.sprite.Group()
        self.ghosts_sprites = pygame.sprite.Group()
        self.score_sprites  = pygame.sprite.Group()
        #
        load_power_up_images()
        load_dead_images()
        load_score_images()
        load_power_dot_images() 
        self.create_entities()
        #
        self.summary = GameSummary()
        self.user_name = ''
        self.read_config()

        self.form = MainForm(self)

        self.start_level(True)
        self.command = Game.NOTHING
        self.clock = pygame.time.Clock()
        self.running     = True
        self.is_game_on  = False
        self.total_plays = 0
    
   
    def start_play(self):
        self.is_game_on = True
        self.total_plays +=1 

    def exit_game(self):
        self.running = False

    def create_bonus(self):
        (r,c) = self.maze.bonus_pos
        (x,y) = self.maze.pos_for_row_col(r,c)
        self.bonus = Bonus((x,y))
        
    def create_entities(self):
        self.maze = Maze(self.all_sprites,self.dots,self.powert_ups,self.score_sprites)

        self.blinky = Blinky((self.all_sprites,self.ghosts_sprites),self.maze)
        self.pinky  = Pinky ((self.all_sprites,self.ghosts_sprites),self.maze)
        self.inky   = Inky  ((self.all_sprites,self.ghosts_sprites),self.maze,self.blinky)
        self.clyde  = Clyde ((self.all_sprites,self.ghosts_sprites),self.maze)

        self.blinky.ghosts = [self.pinky  , self.inky,self.clyde ]
        self.pinky.ghosts  = [self.blinky , self.inky,self.clyde ]
        self.inky.ghosts   = [self.blinky , self.pinky,self.clyde ]
        self.clyde.ghosts  = [self.blinky , self.pinky,self.inky ]
        #
        self.ghosts = [self.blinky,self.pinky,self.inky, self.clyde]
        self.player = Player(self.all_sprites,self.maze, self.ghosts)

        Ghost.player      = self.player
        self.maze.player  = self.player
        self.maze.ghosts  = self.ghosts

   
    def set_not_ready(self,delay,message,cmd):
        self.is_ready      = False
        self.command       = cmd
        self.timer_message = message
        self.started_timer = time.time()
        self.delay_time    = delay

    def set_ready(self):
        t = time.time() - self.started_timer
        self.ghost_mode_duration += t
        self.is_ready = True 
        if self.command == Game.RESTART_GAME:
            self.summary.update(self.player.score,self.level)
            #self.start_level(True)
            pygame.time.delay(2000)
            self.form.set_message (Game.MSG_END_GAME)
            self.is_game_on = False
        elif self.command == Game.NEW_LEVEL:
            self.start_level(False)
        elif self.command == Game.LOST_LIFE:
            self.lost_life()

    def start_level(self,is_restart):
        if is_restart:
            self.level        = 0
            self.player.score = 0
            self.player.lives = 3
        else:
           self.level += 1

        if self.bonus == None:
            self.create_bonus()
        
        self.bonus.set_level(self.level)
        self.bonus_count = 0

        self.maze.new_level()

        self.player.reset()
        for g in self.ghosts:
            g.reset() 

        i =  len(LEVELS) - 1 if self.level >= len(LEVELS) else self.level;
        level_data = LEVELS[i]
        self.modes = level_data['modes']
        self.red_dots_remaining = level_data['red_dots_remaining']

        self.ghost_mode_index = 0
        self.new_ghost_mode()

        self.set_not_ready(NOT_READY_TIME,"Ready",Game.NOTHING)
        self.sound_manager.play_sound(SND_GAME_STARTED)
    
    def lost_life(self):
        for g in self.ghosts:
            g.stopped = False

    def show_level(self):
        score = self.font.render(f'Level: {self.level+1}', True, self.color_text)
        x = 0
        y = WINDOW_HEIGHT - score.get_height()
        self.display_surface.blit(score, (x,y))

    def show_score(self):
        score = self.font.render(f'Score: {self.player.score}', True, self.color_text)
        x = WINDOW_WIDTH  // 3
        y = WINDOW_HEIGHT - score.get_height()
        self.display_surface.blit(score, (x,y))

    def show_not_ready(self):
        t = time.time() - self.started_timer
        t = self.delay_time - t
        if t < 0:
            self.set_ready()
        else:    
            t = round(t) 
            ready = self.font.render(f'{self.timer_message}: {t}', True, self.color_text)
            rect = self.inky.get_start_rect()
            x = rect.centerx - ready.get_width()/2
            y = rect.bottom
            y += CELL_SIZE
            self.display_surface.blit(ready, (x,y))

    def draw_lives(self):
        y = WINDOW_HEIGHT - CELL_SIZE
        x = WINDOW_WIDTH  - CELL_SIZE
        for i in range(self.player.lives):
            self.display_surface.blit(self.player.frames[RIGHT][1],(x,y))
            x -= CELL_SIZE

    def is_dead_ghost(self):
        for ghost in self.ghosts:
            if ghost.state == DEAD:
                return True
        return False

    def new_ghost_mode(self):
        if self.ghost_mode_index < len(LEVELS):
            (mode,duration) = self.modes[self.ghost_mode_index]
            self.ghost_mode = mode
            self.ghost_mode_duration = duration 
            self.ghost_mode_start_time = time.time()
            self.ghost_mode_index += 1
            print(f'New ghost mode {self.ghost_mode} - {self.ghost_mode_duration}')
        elif self.ghost_mode != CHASE:
            self.ghost_mode = CHASE
        else:
            return

        for ghost in self.ghosts:
            if ghost.name == BLINKY and  self.player.total_eaten_pallets <= self.red_dots_remaining:
                ghost.mode = CHASE
            else:
                ghost.mode = self.ghost_mode

    def check_mode(self):
        if not self.is_dead_ghost():    
            td = time.time() - self.ghost_mode_start_time
            if td >= self.ghost_mode_duration:
                self.new_ghost_mode()

    def check_dead_player(self):
        if self.player.state == DEAD:
            if self.player.is_last_frame():
                #pygame.time.delay(2000)
                self.sound_manager.play_sound(SND_DEATH_2)
                if self.player.lives == 1:
                    self.set_not_ready(LOST_LIFE_TIME,Game.MSG_END_GAME,Game.RESTART_GAME)
                    print(Game.MSG_END_GAME)
                else:
                    self.player.lives -= 1
                    self.maze.reset_postions_for_all()
                    self.set_not_ready(LOST_LIFE_TIME,"You lost life",Game.LOST_LIFE)
                    print('You lost life')
       
                return True
        return False
                
    def check_bonus(self):
        if self.bonus.is_active:
            if not self.player.check_bonus(self.bonus):
                self.bonus.update()
        elif self.bonus_count < len(ACTIVATE_BONUS):
            n = ACTIVATE_BONUS[self.bonus_count]
            i = self.player.total_eaten_pallets
            if i >= n:
                self.bonus_count += 1
                self.bonus.activate(True)

    def draw(self):
        self.display_surface.fill(BG_COLOR)
        self.maze.draw_to_screen(self.display_surface)
        
        self.all_sprites.draw( self.display_surface)
        self.show_score()
        self.show_level()
        self.draw_lives()
        #self.maze.draw_grid(self.display_surface)

        if not self.is_ready:
            self.show_not_ready()
     
        if self.bonus.is_active:
            self.bonus.draw( self.display_surface)

        pygame.display.update()

    def draw_menu(self):
        self.display_surface.fill(BG_COLOR)
        self.form.draw(self.display_surface)
        pygame.display.update()

    def run(self):
        fps = 60
        paused = False
        while self.running:
            #dt = self.clock.tick() / 1000 
            dt = self.clock.tick(fps) 
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False 
                elif not self.is_game_on:
                    self.form.handle_controls_events(event)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        paused = not paused
                    elif self.player.state != DEAD:
                        if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                            self.player.state = RIGHT 
                        elif event.key == pygame.K_LEFT  or event.key == pygame.K_a:
                            self.player.state = LEFT
                        elif event.key == pygame.K_UP  or event.key == pygame.K_w:
                            self.player.state = UP
                        elif event.key == pygame.K_DOWN  or event.key == pygame.K_s:
                            self.player.state = DOWN
            # update
            if not paused and self.is_ready and self.is_game_on:
                self.score_sprites.update(dt)
                self.ghosts_sprites.update(dt)
                self.powert_ups.update(dt)
                self.player.update(dt)

                if len(self.maze.dots) == 0:
                    self.set_not_ready(2,"You pass level",Game.NEW_LEVEL)
                    print('You pass the level')
                elif not self.check_dead_player():
                    self.check_mode()
                    self.check_bonus()

            if self.is_game_on:
                self.draw()
            else:
                self.draw_menu()

        self.save_config()  
        self.show_exit_message()

        pygame.quit()
        sys.exit()

    def show_exit_message(self): 
        source = f"""
 It was fun to play with you {self.user_name}, 
 but now it's time to say
 Goodbye  
         """
        font_size = 24
        if self.total_plays == 0:
            source = f"Goodbye {self.user_name}"
            font_size = 40
        fade_font  = pygame.font.SysFont(FONTS, font_size,bold=True,italic = True )
        fade_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        fade_surface_rect = fade_surface.get_rect()
  
        
        # Black screen to start with
        self.display_surface.fill(BLACK)
        pygame.display.update()

        # Fade in to white screen
        fade_in(self.display_surface,fade_surface, fade_surface_rect, WHITE, 5,self.clock,fade_font,source)
        pygame.time.wait(1000) # Wait for 1 second
        
        # Fade out to black screen
        #fade_out(self.screen,fade_surface, fade_surface_rect, WHITE, 5,self.clock,fade_font,source)
        #pygame.time.wait(1000) # Wait for 1 second

    def save_config(self):
        file_path = os.path.join(DATA_FOLDER,SETTINGS_FILE)
        config = configparser.ConfigParser()
        config[SECTION_GENERAL] = {
            KEY_SOUND    : self.sound_manager.is_on, 
            KEY_USER_NAME: self.user_name
        }  
    
        if not config.has_section(SECTION_SUMMARY):
            config.add_section(SECTION_SUMMARY)
        config.set(SECTION_SUMMARY, KEY_TOTAL_GAMES, f"{self.summary.total_games}")
        config.set(SECTION_SUMMARY, KEY_HIGHT_LEVEL, f"{self.summary.highest_level}" )
        config.set(SECTION_SUMMARY, KEY_HIGHT_SCORE, f"{self.summary.highest_score}")  
        config.set(SECTION_SUMMARY, KEY_AVG_LEVEL  , f"{self.summary.avg_level}"  )  
        config.set(SECTION_SUMMARY, KEY_AVG_SCORE  , f"{self.summary.avg_score}"  )  

        os.makedirs(DATA_FOLDER, exist_ok=True)  
        with open(file_path, 'w') as configfile:
            config.write(configfile)

    def read_config(self):
        file_path = os.path.join(DATA_FOLDER,SETTINGS_FILE)
        if not os.path.isfile(file_path):
            self.save_config()
            return
        config = configparser.ConfigParser()
        config.read(file_path)

        section = SECTION_GENERAL
        if config.has_option(section,KEY_SOUND):
            self.sound_manager.is_on  = config.getboolean(section, KEY_SOUND , fallback=self.sound_manager.is_on )
        if config.has_option(section,KEY_USER_NAME):
            self.user_name = config.get(section,KEY_USER_NAME)

        section = SECTION_SUMMARY
        if config.has_option(section,KEY_TOTAL_GAMES):
            self.summary.total_games   = config.getint(section, KEY_TOTAL_GAMES , fallback=self.summary.total_games)
        if config.has_option(section,KEY_HIGHT_LEVEL):
            self.summary.highest_level   = config.getint(section, KEY_TOTAL_GAMES , fallback=self.summary.highest_level)
        if config.has_option(section,KEY_HIGHT_SCORE):
            self.summary.highest_score   = config.getint(section, KEY_HIGHT_SCORE , fallback=self.summary.highest_score)
        if config.has_option(section,KEY_AVG_LEVEL):
            self.summary.avg_level   = config.getfloat(section, KEY_AVG_LEVEL , fallback=self.summary.avg_level)
        if config.has_option(section,KEY_AVG_SCORE):
            self.summary.avg_score   = config.getfloat(section, KEY_AVG_SCORE , fallback=self.summary.avg_score)

def get_resource_path():
   base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
   return os.path.join(base_path,ASSET_FOLDER)

if __name__ == '__main__':
    game = Game()
    game.run() 