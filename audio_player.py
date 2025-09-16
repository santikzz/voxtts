import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame
import threading

SOUNDS_PATH = os.path.join(os.path.dirname(__file__), "vox")

class AudioPlayer:
    def __init__(self):
        pygame.mixer.init()
        self.volume = 0.7
        self.word_spacing = 100
        self.is_playing = False
        self.stop_playback = False
    
    def set_volume(self, volume):
        self.volume = max(0.0, min(1.0, volume))
    
    def set_word_spacing(self, spacing):
        self.word_spacing = max(0, spacing)
    
    def stop(self):
        self.stop_playback = True
        pygame.mixer.stop()
        self.is_playing = False
    
    def play_word(self, word):
        if self.stop_playback:
            return False
        sound_file = os.path.join(SOUNDS_PATH, f"{word}.wav")
        if os.path.exists(sound_file):
            sound = pygame.mixer.Sound(sound_file)
            sound.set_volume(self.volume)
            sound.play()
            return sound
        return None
    
    def play_text(self, text):
        self.stop_playback = False
        self.is_playing = True
        words = text.split()
        
        for word in words:
            if self.stop_playback:
                break
                
            word_clean = word.lower().strip('.,!?')
            sound = self.play_word(word_clean)
            
            if sound:
                pygame.time.wait(int(sound.get_length() * 1000) + self.word_spacing)
        
        self.is_playing = False