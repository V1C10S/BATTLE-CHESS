import random
import tile
import entities
import rules
import power
import sound_utils
import game

# ======== GLOBAL ======== #

ia_ready = True  

# ======== INIT ======== #

def init():
    print("ia.py initialized!")


def get_enemy():
    for e in entities.all_entities:
        if e.color == "black" and e.alive:
            return e
    return None


def get_player():
    for e in entities.all_entities:
        if e.color == "white" and e.alive:
            return e
    return None

# ======== IA MOVING ======== #

def find_move(enemy):
    possible_moves = enemy.get_possible_moves()
    if not possible_moves:
        return None

    player = get_player()
    if not player:
        return random.choice(possible_moves)

    for move in possible_moves:
        piece_at = entities.get_piece_at(*move)
        if piece_at and piece_at.color == "white":
            print("Decided to capture")
            return move


    best_power = None
    best_dist = 999
    for p in power.active_powers:
        px, py = p["pos"]
        for move in possible_moves:
            dist = abs(move[0] - px) + abs(move[1] - py)
            if dist < best_dist:
                best_dist = dist
                best_power = move
    if best_power:
        print("Moving toward a power-up")
        return best_power

    best_move = None
    best_distance = 999
    for move in possible_moves:
        dist = abs(move[0] - player.x) + abs(move[1] - player.y)
        if dist < best_distance:
            best_distance = dist
            best_move = move
    if best_move:
        print("Moving closer")
        return best_move

    return random.choice(possible_moves)

def make_move():
    global ia_ready
    if not ia_ready:
        return None

    enemy = get_enemy()
    if not enemy or not enemy.alive:
        return None

    ia_ready = False  

    move = find_move(enemy)
    if not move:
        print(" No valid moves")
        ia_ready = True
        return None

    if not rules.resolve_move(enemy, move):
        print("invalid move")
        ia_ready = True
        return None

    enemy.move(*move)

    power.check_collision(enemy)
    power.register_move()

    game.turn = "white"
    ia_ready = True
    print("Turn ended")
    return "white"
