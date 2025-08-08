import eel
import pygame
pygame.mixer.init()
@eel.expose
def play_assistant_sound():
    sound_file=r"C:\Users\Manikrishna\OneDrive\jarvis\frontend\assets\audio\start_sound.mp3"
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()