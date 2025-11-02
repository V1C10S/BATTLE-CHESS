import pgzrun
from pygame import Rect
import random
import math

import tile
import menu
import game
import pause
import entities
import anima
import rules
import settings
import sound_utils
import power
import ia

# ========== GLOBAL ============== #

state = "menu"

# ========== BOOT ============== #

def boot():
    tile.init()
    menu.init()
    game.init()
    pause.init()
    entities.init()
    anima.init()
    rules.init()
    settings.init()
    
    print("")

# ========== PX ============== #    

TITLE = "BATTLE CHESS"
WIDTH = 1024
HEIGHT = 1024

TILES_X = 8
TILES_Y = 8

FPS = 60

TILE_SIZE = min(WIDTH // TILES_X, HEIGHT // TILES_Y)

BOARD_X_OFFSET = (WIDTH - TILE_SIZE * TILES_X) // 2
BOARD_Y_OFFSET = (HEIGHT - TILE_SIZE * TILES_Y) // 2

# ========== DRAW ============== #

def draw():
    screen.clear()
    screen.fill('black')
    if state == "menu":
        menu.draw(screen)
    elif state == "game":
        game.draw(screen)
    elif state == "pause":
        pause.draw(screen)
    elif state == "settings":
        settings.draw(screen)

# ========== UPDATE ============== #

def update():
    global state
    if state == "menu":
        new = menu.update()
        if new:
            state = new
    elif state == "game":
        new = game.update()
        if new:
            state = new
        anima.update()
    elif state == "pause":
        new = pause.update()
    elif state == "settings":
        new = settings.update()
        if new:
            state = new

# ========== MOUSE ============== #

def on_mouse_down(pos):
    global state
    if state == "menu":
        new = menu.on_mouse_down(pos)
        if new:
            state = new
            if state == "game":
                sound_utils.play_piece_move()
    elif state == "game":
        game.on_mouse_down(pos)
        sound_utils.play_piece_move()
    elif state == "pause":
        new = pause.on_mouse_down(pos)
    elif state == "settings":
        new = settings.on_mouse_down(pos)
        if new:
            state = new
    pass

# ========== KEY ============== #

def on_key_down(key):
    global state
    if state == "game":
        if key == keys.ESCAPE:
            state = "pause"
            sound_utils.play_piece_move()
        else:
            game.on_key_down(key)
    elif state == "pause":
        if key == keys.ESCAPE:
            state = "game"
        else:
            new = pause.on_key_down(key)
            if new:
                state = new
    elif state == "menu":
        new = menu.on_key_down(key)
    elif state == "settings":
        new = settings.on_key_down(key)
        if new:
            state = new
    pass

boot()
pgzrun.go()
