from pygame import Rect

# ========== GLOBALS ========== #

botao_continuar = None
botao_menu = None
hover_continuar = False
hover_menu = False

# ========== INIT ========== #

def init():
    global botao_continuar, botao_menu
    botao_continuar = Rect(306, 330, 400, 80)
    botao_menu = Rect(306, 460, 400, 80)
    print("pause.py initialized")

# ========== DRAW ========== #

def draw(screen):
    screen.fill((15, 15, 15))

    screen.draw.text(
        "PAUSED",
        center=(512, 200),
        fontsize=80,
        color=(255, 255, 255)
    )

    color_cont = (50, 184, 198) if hover_continuar else (33, 128, 141)
    screen.draw.filled_rect(botao_continuar, color_cont)
    screen.draw.text(
        "CONTINUE",
        center=botao_continuar.center,
        fontsize=42,
        color=(255, 255, 255)
    )

    color_menu = (232, 50, 70) if hover_menu else (192, 21, 47)
    screen.draw.filled_rect(botao_menu, color_menu)
    screen.draw.text(
        "MENU",
        center=botao_menu.center,
        fontsize=42,
        color=(255, 255, 255)
    )

    screen.draw.text(
        "Press ESC to return to the game",
        center=(512, 700),
        fontsize=24,
        color=(180, 180, 180)
    )

# ========== UPDATE ========== #

def update(mouse_pos=None):
    global hover_continuar, hover_menu
    if mouse_pos:
        hover_continuar = botao_continuar.collidepoint(mouse_pos)
        hover_menu = botao_menu.collidepoint(mouse_pos)
    return None

# ========== MOUSE ========== #

def on_mouse_down(pos):
    if botao_continuar.collidepoint(pos):
        print("Returning to game")
        return "game"
    if botao_menu.collidepoint(pos):
        print("Returning to menu")
        return "menu"
    return None

# ========== KEY ========== #

def on_key_down(key):
    from pgzero.keyboard import keys
    if key == keys.ESCAPE:
        print("Resuming game")
        return "game"
    return None
