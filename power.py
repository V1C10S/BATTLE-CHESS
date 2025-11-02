import random
import tile
import entities

from pgzero.loaders import images, sounds

# ======== GLOBAL ======== #

active_powers = []
POWER_TYPES = ["bishop", "knight", "rook", "queen"]
POWER_FOLDER = "power"

MIN_POWERS = 4
MAX_POWERS = 5
RESPAWN_EVERY_MOVES = 10
move_counter = 0

# ======== SPAWN ======== #

def spawn_random_powers(count=1):
    print(f"[DEBUG] Tentando gerar {count} poderes...")

    empty_tiles = [
        (x, y)
        for x in range(tile.TILES_X)
        for y in range(tile.TILES_Y)
        if not entities.get_piece_at(x, y)
        and (x, y) not in [p["pos"] for p in active_powers]
    ]
    print(f"[DEBUG] Tiles vazias disponíveis: {len(empty_tiles)}")

    if not empty_tiles:
        return

    random.shuffle(empty_tiles)

    for i in range(min(count, len(empty_tiles))):
        pos = empty_tiles[i]
        ptype = random.choice(POWER_TYPES)
        actor_name = f"{POWER_FOLDER}/{ptype}"

        try:
            _ = images.load(actor_name)
        except Exception as e:
            print(f"[ERRO IMAGEM] {actor_name}.png não encontrado: {e}")
            continue

        active_powers.append({
            "type": ptype,
            "pos": pos,
            "image": actor_name,
            "alpha": random.randint(150, 255),
            "dir": random.choice([-1, 1])
        })

    print(f"[SPAWN] Novos poderes: {len(active_powers)} no total.")

# ======== DRAW ======== #

def draw(screen):
    for p in active_powers:
        gx, gy = p["pos"]
        px, py = tile.grid_to_pixel(gx, gy)
        try:
            img = images.load(p["image"])
            img.set_alpha(p["alpha"])
            screen.blit(p["image"], (
                px + tile.TILE_SIZE // 4,
                py + tile.TILE_SIZE // 4
            ))
        except Exception as e:
            print(f"[DRAW ERROR] {p['type']}: {e}")

# ======== UPDATE ======== #

def update():
    for p in active_powers:
        p["alpha"] += p["dir"] * 3
        if p["alpha"] >= 255:
            p["alpha"] = 255
            p["dir"] = -1
        elif p["alpha"] <= 150:
            p["alpha"] = 150
            p["dir"] = 1

# ======== COLLISION ======== #

def check_collision(piece):
    global active_powers

    for p in active_powers[:]:
        if (p["pos"][0], p["pos"][1]) == (piece.x, piece.y):
            apply_power(piece, p["type"])  
            active_powers.remove(p)
            try:
                sounds.move.play()
            except:
                pass
            print(f"{piece.color.upper()} pegou o poder {p['type'].upper()}")
            break

# ======== APPLY POWER ======== #

def apply_power(piece, ptype):
    piece.power = ptype
    piece.power_turns = 5

# ======== CLEANUP ======== #

def update_powers():
    for e in entities.all_entities:
        if hasattr(e, "power_turns"):
            if e.power_turns > 0:
                e.power_turns -= 1
            elif e.power_turns == 0 and e.power:
                print(f"{e.color.upper()} perdeu o poder {e.power.upper()}")
                e.power = None
                e.power_turns = -1

# ======== TURNING ======== #

def register_move():
    global move_counter
    move_counter += 1  
    print(f"[TURNO] Contador: {move_counter}")

    update_powers()  

    if move_counter >= RESPAWN_EVERY_MOVES:
        if len(active_powers) < MAX_POWERS:
            spawn_random_powers(1)
            print("Novo poder surgiu!")

# ======== MAINTENANCE ======== #

def maintain_power_count():
    target = random.randint(MIN_POWERS, MAX_POWERS)

    if len(active_powers) < target:
        spawn_random_powers(target - len(active_powers))
    elif len(active_powers) > MAX_POWERS:
        excess = len(active_powers) - MAX_POWERS
        for _ in range(excess):
            drop = random.choice(active_powers)
            active_powers.remove(drop)

    print(f"Atualmente: {len(active_powers)} poderes ativos (meta: {target})")
