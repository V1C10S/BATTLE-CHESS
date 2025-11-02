from pygame import Rect
import sound_utils
from pgzero.loaders import sounds

mute = False
menu_button = None
play_button = None

def init():
    global menu_button, play_button
    menu_button = Rect(850, 40, 80, 80)
    play_button = Rect(750 // 2 - 12, 320, 256, 96)
    print("menu.py inicializado!")

def draw(screen):
    screen.fill((205, 183, 158))
    screen.blit("image", (0, 0))
    screen.blit("menu", menu_button.topleft)
    screen.blit("play", play_button.topleft)

def update():
    return None

def on_mouse_down(pos):
    if menu_button.collidepoint(pos):
        print("Opening configurations")
        sound_utils.play_piece_move()
        sound_utils.play_ambience()
        return "settings"

    play_rect = Rect((800 // 2 - 128, 500), (256, 96))
    if play_rect.collidepoint(pos):
        print("Instance game")
        sound_utils.play_piece_move()
        sound_utils.stop_ambience() 
        return "game"
    
    return None

def on_key_down(key):
    return None
