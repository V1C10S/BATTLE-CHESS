import tile
import entities
import sound_utils
import power
import ia

from pygame import Rect

# ========== GLOBAL ============== #

selected_tile = None
selected_piece = None
possible_moves = []
setup_created = False
turn = 'white'
game_over = False
winner = None
ambience_started = False

# ========== INIT ============== #

def init():
    global selected_tile, selected_piece, possible_moves
    global setup_created, turn, game_over, winner, ambience_started

    selected_tile = None
    selected_piece = None
    possible_moves = []
    setup_created = False
    turn = 'white'
    game_over = False
    winner = None
    ambience_started = False

    entities.init()
    power.active_powers.clear()
    power.move_counter = 0
    print("game.py initialized!")

# ========== DRAW ============== #

def draw(screen):
    global setup_created

    if not setup_created:
        entities.create_battle_test()
        power.spawn_random_powers(3)
        setup_created = True
        sound_utils.play_ambience()

    tile.draw(screen)

    for mov_x, mov_y in possible_moves:
        tile.highlight_tile(screen, mov_x, mov_y, (255, 255, 0))

    entities.draw_all(screen)

    if selected_tile:
        tile.highlight_tile(screen, selected_tile[0], selected_tile[1], (255, 255, 0))

    power.draw(screen)

    if game_over:
        screen.draw.filled_rect(Rect(200, 300, 400, 200), (0, 0, 0))
        screen.draw.text(f"{winner.upper()} WINS!", center=(400, 350), fontsize=48, color=(255, 255, 0))
        screen.draw.text("Returning to menu in 3s...", center=(400, 420), fontsize=24, color=(255, 255, 255))
    else:
        screen.draw.text(f"Turn: {turn.upper()}", (10, 10), fontsize=24, color=(255, 255, 255))

# ========== UPDATE ============== #

def update(dt=1/60):
    global game_over, winner, ambience_started

    if not ambience_started:
        try:
            sound_utils.play_ambience()
            ambience_started = True
        except Exception as e:
            print("Erro ao iniciar ambience:", e)

    for e in entities.all_entities:
        if e.alive:
            e.update(dt)

    if not game_over and turn == "black" and ia.ia_ready:
        ia.make_move()

    power.update()

    if game_over:
        import time
        if not hasattr(update, 'victory_time'):
            update.victory_time = time.time()
        if time.time() - update.victory_time > 3:
            del update.victory_time
            sound_utils.stop_ambience()
            ambience_started = False
            init()
            return "menu"
    return None

# ========== MOUSE ============== #

def on_mouse_down(pos):
    global selected_tile, selected_piece, possible_moves, turn, game_over, winner

    if game_over or turn != "white":
        return

    grid_pos = tile.pixel_to_grid(pos[0], pos[1])
    if not grid_pos:
        return

    selected_tile = grid_pos
    clicked_piece = entities.get_piece_at(*grid_pos)

    if selected_piece and selected_piece.alive:
        if grid_pos in possible_moves:
            dest_tile = tile.get_tile(*grid_pos)
            captured = False

            if dest_tile and dest_tile['occupied']:
                if dest_tile['occupied'].color != selected_piece.color:
                    captured = True
                    winner = selected_piece.color

            selected_piece.move(*grid_pos)
            power.register_move()

            entities.deselect_all()
            selected_piece = None
            possible_moves = []

            if captured:
                game_over = True
                print(f"{winner.upper()} WINS!")
            else:
                turn = 'black'
        else:
            entities.deselect_all()
            selected_piece = None
            possible_moves = []
    else:
        if clicked_piece and clicked_piece.color == "white" and clicked_piece.alive:
            entities.deselect_all()
            clicked_piece.selected = True
            selected_piece = clicked_piece
            possible_moves = clicked_piece.get_possible_moves()
            tile_info = tile.get_tile(*grid_pos)
            print(f"Selected: {clicked_piece.color} at {tile_info['notation']}")
            print(f"Moves: {possible_moves}")
        else:
            possible_moves = []
            
# ========== KEY ============== #

def on_key_down(key):
    return None
