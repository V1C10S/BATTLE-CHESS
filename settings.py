import sound_utils

from pygame import Rect
from pgzero.loaders import sounds

# ========== GLOBAL ============== #

volume = 50  
sfx_volume = 50 
music_volume = 50

slider_music = None
slider_sfx = None
button_back = None
button_exit = None
is_dragging_music = False
is_dragging_sfx = False

mouse_held = False
mouse_pos = (0, 0)

# ========== INIT ============== #

def init():
    global slider_music, slider_sfx, button_back, button_exit

    slider_music = {
        'x': 300,
        'y': 420,  
        'width': 450,
        'height': 16,
        'handle_x': 300 + (music_volume / 100) * 450,
        'handle_radius': 18
    }

    slider_sfx = {
        'x': 300,
        'y': 540,  
        'width': 450,
        'height': 16,
        'handle_x': 300 + (sfx_volume / 100) * 450,
        'handle_radius': 18
    }

    button_back = Rect(412, 720, 200, 70)

    button_exit = Rect(412, 820, 200, 70)

    print("settings.py initialized!")

# ========== DRAW ============== #

def draw(screen):
    screen.fill((30, 30, 30))

    screen.draw.text (
    "SETTINGS", center=(512, 180), fontsize=70, color=(255,255,255))

    screen.draw.text("Music", (180, 405), fontsize=40, color=(255,255,255))
    slider_rect_music = Rect(slider_music['x'], slider_music['y'], slider_music['width'], slider_music['height'])
    screen.draw.filled_rect(slider_rect_music, (100, 100, 100))
    progress_width_music = int((music_volume / 100) * slider_music['width'])
    if progress_width_music > 0:
        progress_rect_music = Rect(slider_music['x'], slider_music['y'], progress_width_music, slider_music['height'])
        screen.draw.filled_rect(progress_rect_music, (33, 128, 141))
    screen.draw.filled_circle((int(slider_music['handle_x']), slider_music['y'] + 8),
                              slider_music['handle_radius'], (50, 184, 198))
    screen.draw.circle((int(slider_music['handle_x']), slider_music['y'] + 8),
                       slider_music['handle_radius'], (255, 255, 255))
    screen.draw.text(f"{music_volume}%", (780, 405), fontsize=35, color=(255,255,255))

    screen.draw.text("SFX", (180, 525), fontsize=40, color=(255,255,255))
    slider_rect_sfx = Rect(slider_sfx['x'], slider_sfx['y'], slider_sfx['width'], slider_sfx['height'])
    screen.draw.filled_rect(slider_rect_sfx, (100, 100, 100))
    progress_width_sfx = int((sfx_volume / 100) * slider_sfx['width'])
    if progress_width_sfx > 0:
        progress_rect_sfx = Rect(slider_sfx['x'], slider_sfx['y'], progress_width_sfx, slider_sfx['height'])
        screen.draw.filled_rect(progress_rect_sfx, (33, 128, 141))
    screen.draw.filled_circle((int(slider_sfx['handle_x']), slider_sfx['y'] + 8),
                              slider_sfx['handle_radius'], (50, 184, 198))
    screen.draw.circle((int(slider_sfx['handle_x']), slider_sfx['y'] + 8),
                       slider_sfx['handle_radius'], (255, 255, 255))
    screen.draw.text(f"{sfx_volume}%", (780, 525), fontsize=35, color=(255,255,255))


    screen.draw.filled_rect(button_back, (192, 21, 47))
    screen.draw.text("BACK", center=button_back.center, fontsize=35, color=(255,255,255))

    screen.draw.filled_rect(button_exit, (128, 0, 0))
    screen.draw.text("EXIT", center=button_exit.center, fontsize=35, color=(255,255,255))


    screen.draw.text("Drag the sliders or press ESC to go back",
                     center=(512, 940), fontsize=22, color=(150, 150, 150))


# ========== UPDATE ============== #

def update():
    global music_volume, sfx_volume, mouse_pos

    if not mouse_held:
        return None 

    if is_dragging_music and not is_dragging_sfx:
        new_x = max(slider_music['x'], min(mouse_pos[0], slider_music['x'] + slider_music['width']))
        slider_music['handle_x'] = new_x
        music_volume = int(((new_x - slider_music['x']) / slider_music['width']) * 100)

    elif is_dragging_sfx and not is_dragging_music:
        new_x = max(slider_sfx['x'], min(mouse_pos[0], slider_sfx['x'] + slider_sfx['width']))
        slider_sfx['handle_x'] = new_x
        sfx_volume = int(((new_x - slider_sfx['x']) / slider_sfx['width']) * 100)

    sound_utils.set_music_volume(music_volume)
    sound_utils.set_sfx_volume(sfx_volume)

    return None

# ========== MOUSE ============== #

def on_mouse_down(pos):
    global is_dragging_music, is_dragging_sfx, mouse_held, mouse_pos
    mouse_held = True         
    mouse_pos = pos            

    slider_rect_music = Rect(
        slider_music['x'],
        slider_music['y'] - 10,
        slider_music['width'],
        slider_music['height'] + 20
    )
    if slider_rect_music.collidepoint(pos):
        is_dragging_music = True
        new_x = max(slider_music['x'], min(pos[0], slider_music['x'] + slider_music['width']))
        slider_music['handle_x'] = new_x
        global music_volume
        music_volume = int(((new_x - slider_music['x']) / slider_music['width']) * 100)
        return None

    slider_rect_sfx = Rect(
        slider_sfx['x'],
        slider_sfx['y'] - 10,
        slider_sfx['width'],
        slider_sfx['height'] + 20
    )
    if slider_rect_sfx.collidepoint(pos):
        is_dragging_sfx = True
        new_x = max(slider_sfx['x'], min(pos[0], slider_sfx['x'] + slider_sfx['width']))
        slider_sfx['handle_x'] = new_x
        global sfx_volume
        sfx_volume = int(((new_x - slider_sfx['x']) / slider_sfx['width']) * 100)
        return None

    if button_back.collidepoint(pos):
        print("Returning to menu")
        return "menu"
    
    if button_exit.collidepoint(pos):
        print("Exiting game")
        quit()

    return None

def on_mouse_up(pos):
    global mouse_held, is_dragging_music, is_dragging_sfx
    mouse_held = False
    is_dragging_music = False
    is_dragging_sfx = False

# ========== KEY ============== #

def on_key_down(key):
    from pgzero.keyboard import keys
    if key == keys.ESCAPE:
        print("Returning to menu")
        return "menu"
    return None

sound_utils.set_music_volume(music_volume)
sound_utils.set_sfx_volume(sfx_volume)