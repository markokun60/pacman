import pygame
import os  
from settings import * 


"""Module to manage sounds. We load all kind of sounds here."""

class SoundManager:
    def __init__(self):
        self.is_on = True
        pygame.mixer.pre_init()
        self.sounds = {}
      
        
        self.__load_sound("game_start.wav"     , SND_GAME_STARTED)
        self.__load_sound("eat_ghost.wav"      , SND_EAT_GHOST)
        self.__load_sound("power_pellet.wav"   , SND_EAT_POWER_UP)
        self.__load_sound("eat_fruit.wav"      , SND_EAT_BONUS)   
        self.__load_sound("death_1.wav"        , SND_DEATH_1)
        self.__load_sound("death_2.wav"        , SND_DEATH_2)
        self.__load_sound("retreating.wav"     , SND_BACK_TO_HOME)

        self.munch  = []
        self.__load_sound("munch_1.wav"        , SND_MUNCH_1)
        self.__load_sound("munch_2.wav"        , SND_MUNCH_2)
        self.munch.append(SND_MUNCH_1)
        self.munch.append(SND_MUNCH_2)
   
        #self.background_music = "background_menu"


    def __load_sound(self, filepath: str,name: str,
                    cool_down: float=0,
                    volume: float=1.0):
        """Private method that will load the sound from filepath and then updates the self.sounds dict with
        sound, lastplayed and cool_down. We do that to keep some delay in playing a particular sound."""
        filepath = os.path.join(ASSET_FOLDER,FOLDER_SOUNDS,filepath)
        sound = pygame.mixer.Sound(filepath)
        sound.set_volume(volume) 
        self.sounds[name] = {"sound": sound, 
                             "last_played": 0, 
                             "cool_down": cool_down}
        
    def play_sound(self, name: str):
        """This is for playing sounds, not background music. We check if thhe sound is available in the dict and
        it has been at least cool_down period since it was last played."""
        if not self.is_on:
            return
        if name not in self.sounds:
            print(f"Invalid name of sound: {name}")
            return
        sound = self.sounds[name]['sound']
        last_played  = self.sounds[name]['last_played']
        cool_down    = self.sounds[name]['cool_down']
        current_time = pygame.time.get_ticks()
        if current_time - last_played > cool_down:
            sound.play()
            self.sounds[name]['last_played'] = current_time

    def play_music(self, loop=True, start_time=49, volume=0.7):
        if not self.is_on:
            return
        """Plays background music using pygame.mixer.music"""
        music_path = f"assets/sounds/{self.background_music}.mp3"
        try:
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(-1 if loop else 0, start_time)
        except pygame.error as e:
            print(f"[ERROR] Failed to load background music: {e}")

    def stop_music(self):
        """Stops the background music."""
        pygame.mixer.music.stop()

        
    
