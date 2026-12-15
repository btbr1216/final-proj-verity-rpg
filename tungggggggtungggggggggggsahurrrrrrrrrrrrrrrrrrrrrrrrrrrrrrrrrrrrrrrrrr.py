import pygame
import tkinter

import threading
import time
from PIL import Image

pygame.init() # play background music
pygame.mixer.music.set_volume(1.0)

pygame.mixer.music.load("Verity Hardtekk.mp3")
pygame.mixer.music.play()
def play():
    while True:
        time.sleep(120)
        pygame.mixer.music.set_pos(0)
        pygame.mixer.music.play()
        print("i want to crack netanyahu")

t = threading.Thread(target=play)
t.start()

