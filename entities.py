import tile
import anima
import sound_utils
import power

# ========== CONSTANTES ========== #

WHITE_X_OFFSET = -65
WHITE_Y_OFFSET = -100
BLACK_X_OFFSET = -65
BLACK_Y_OFFSET = -80
SPRITE_WIDTH = 128
SPRITE_HEIGHT = 128

# ========== GLOBAIS ========== #

all_entities = []
player_pieces = []
enemy_pieces = []

# ========== CLASSES ========== #

class Player:
    def __init__(self, x, y, color, control="player"):
        self.x = x
        self.y = y
        self.color = color
        self.alive = True
        self.selected = False
        self.has_moved = False
        self.pixel_x, self.pixel_y = tile.grid_to_pixel(x, y)
        self.move_target_pixel = None
        self.move_start = None
        self.move_time = 0
        self.move_duration = 3.0
        self.moving = False
        self.move_delay = 0
        self.move_delay_duration = 1.0
        self.pending_move = True
        self.time_since_action = 0
        self.power = None
        self.power_turns = -1

        if control == "player":
            self.anims = {
                "w": anima.AnimatedSprite("w_", "", "w_", 95, 0, 0),
                "a": anima.AnimatedSprite("a_", "", "a_", 95, 0, 0),
                "s": anima.AnimatedSprite("s_", "", "s_", 95, 0, 0),
                "d": anima.AnimatedSprite("d_", "", "d_", 95, 0, 0),
                "afk": anima.AnimatedSprite("def_", "", "def_", 1, 0, 0),
            }
        else:
            self.anims = {
                "w": anima.AnimatedSprite("w_ia", "", "w_ia", 95, 0, 0),
                "a": anima.AnimatedSprite("a_ia", "", "a_ia", 95, 0, 0),
                "s": anima.AnimatedSprite("s_ia", "", "s_ia", 95, 0, 0),
                "d": anima.AnimatedSprite("d_ia", "", "d_ia", 95, 0, 0),
                "afk": anima.AnimatedSprite("def_ia", "", "def_ia", 1, 0, 0),
            }

        self.current_dir = "afk"
        self.anim = self.anims[self.current_dir]

        tile_info = tile.get_tile(x, y)
        if tile_info:
            tile_info["occupied"] = self

    def move(self, new_x, new_y):
        self.time_since_action = 0
        dx = new_x - self.x
        dy = new_y - self.y

        if dx == 0 and dy == -1: self.current_dir = "w"
        elif dx == 0 and dy == 1: self.current_dir = "s"
        elif dx == -1 and dy == 0: self.current_dir = "a"
        elif dx == 1 and dy == 0: self.current_dir = "d"

        self.anim = self.anims[self.current_dir]
        self.anim.reset()

        self.move_start = (self.pixel_x, self.pixel_y)
        self.move_target_pixel = tile.grid_to_pixel(new_x, new_y)
        self.move_time = 0
        self.move_delay = 0
        self.pending_move = True
        self.moving = False
        self.target_grid = (new_x, new_y)

        old_tile = tile.get_tile(self.x, self.y)
        if old_tile: old_tile["occupied"] = None
        self.x, self.y = new_x, new_y
        new_tile = tile.get_tile(new_x, new_y)
        if new_tile: new_tile["occupied"] = self

    def update(self, dt):
        self.time_since_action += dt

        if self.pending_move:
            self.move_delay += dt
            if self.move_delay >= self.move_delay_duration:
                self.pending_move = False
                self.moving = True
            self.anim.update(dt)
            return

        if self.moving and self.move_start and self.move_target_pixel:
            self.move_time += dt
            t = min(self.move_time / self.move_duration, 1.0)
    
            start_x, start_y = self.move_start
            target_x, target_y = self.move_target_pixel

            self.pixel_x = start_x + (target_x - start_x) * t
            self.pixel_y = start_y + (target_y - start_y) * t
            self.anim.update(dt)

            if t >= 1.0:
                self.moving = False
                self.pixel_x, self.pixel_y = target_x, target_y
                sound_utils.play_piece_move()
                power.check_collision(self)
                
        else:
            if self.time_since_action > 5 and self.current_dir != "afk":
                self.current_dir = "afk"
                self.anim = self.anims["afk"]
                self.anim.reset()

            self.anim.update(dt)

    def draw(self, screen):
        offset_x = -SPRITE_WIDTH // 2 + (WHITE_X_OFFSET if self.color == "white" else BLACK_X_OFFSET)
        offset_y = -SPRITE_HEIGHT // 2 + (WHITE_Y_OFFSET if self.color == "white" else BLACK_Y_OFFSET)
        self.anim.x = self.pixel_x + offset_x
        self.anim.y = self.pixel_y + offset_y
        self.anim.draw(screen)

    def get_possible_moves(self):
        moves = []
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        for dx, dy in directions:
            nx, ny = self.x + dx, self.y + dy
            if tile.is_valid_position(nx, ny):
                dest = tile.get_tile(nx, ny)
                if not dest['occupied'] or dest['occupied'].color != self.color:
                    moves.append((nx, ny))


        extra = []
        if self.power:
            if self.power == "knight":
                extra = self._moves_cavalo()
            elif self.power == "bishop":
                extra = self._moves_bispo()
            elif self.power == "rook":
                extra = self._moves_torre()
            elif self.power == "queen":
                extra = self._moves_rainha()
            for m in extra:
                if m not in moves:
                    moves.append(m)

        return [(x, y) for (x, y) in moves if tile.is_valid_position(x, y)]

    def _moves_cavalo(self):
        moves = []
        for dx, dy in [(-2, -1), (-2, 1), (2, -1), (2, 1), (-1, -2), (1, -2), (-1, 2), (1, 2)]:
            nx, ny = self.x + dx, self.y + dy
            if tile.is_valid_position(nx, ny):
                dest = tile.get_tile(nx, ny)
                if not dest["occupied"] or dest["occupied"].color != self.color:
                    moves.append((nx, ny))
        return moves

    def _moves_bispo(self):
        return self._moves_line([(-1, -1), (-1, 1), (1, -1), (1, 1)])

    def _moves_torre(self):
        return self._moves_line([(-1, 0), (1, 0), (0, -1), (0, 1)])

    def _moves_rainha(self):
        return self._moves_line([
            (-1, -1), (-1, 1), (1, -1), (1, 1),
            (-1, 0), (1, 0), (0, -1), (0, 1)
        ])

    def _moves_line(self, directions):
        moves = []
        for dx, dy in directions:
            nx, ny = self.x + dx, self.y + dy
            while tile.is_valid_position(nx, ny):
                dest = tile.get_tile(nx, ny)
                if dest["occupied"]:
                    if dest["occupied"].color != self.color:
                        moves.append((nx, ny))
                    break
                moves.append((nx, ny))
                nx += dx
                ny += dy
        return moves

# ========== FUNÇÕES AUXILIARES ========== #

def init():
    global all_entities, player_pieces, enemy_pieces
    all_entities = []
    player_pieces = []
    enemy_pieces = []

def create_battle_test():
    init()
    p1 = Player(0, 7, "white")
    p2 = Player(7, 0, "black", "ia")
    player_pieces.append(p1)
    enemy_pieces.append(p2)
    all_entities.extend([p1, p2])
    print("Battle created: White vs Black")

def draw_all(screen):
    for e in all_entities:
        if e.alive:
            e.draw(screen)

def get_piece_at(x, y):
    t = tile.get_tile(x, y)
    if t and t["occupied"]:
        return t["occupied"]
    return None

def deselect_all():
    for p in all_entities:
        p.selected = False