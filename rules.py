import entities
import tile

# ========== INIT ============== #

def init():
    print("rules.py initialized!")

def validate_move(piece, origin, destination):
    return True

# ========== MATE ============== #

def calculate_damage(attacker, defender):
    return 0

def resolve_move(piece, destination):
    dest_piece = entities.get_piece_at(*destination)

    if not dest_piece:
        return True

    if dest_piece.color != piece.color:
        if getattr(piece, "power", None):
            dest_piece.alive = False
            print(f"{piece.color} used {piece.power} power and destroyed {dest_piece.color}")
            return True
        else:
            dest_piece.alive = False
            print(f"{piece.color} captured {dest_piece.color}")
            return True
    return False
