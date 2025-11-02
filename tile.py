from pygame import Rect
import pgzrun

from config import TILES_X, TILES_Y, TILE_SIZE, BOARD_X_OFFSET, BOARD_Y_OFFSET




# ========== COLORS ============== #

COLOR_LIGHT = (221, 199, 181)
COLOR_DARK = (197, 154, 109)

# ========== GRID ============== #

grid = []

LETTERS = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
NUMBERS = ['8', '7', '6', '5', '4', '3', '2', '1']

# ========== INIT ============== #

def init():
    global grid
    grid = []
    for y in range(TILES_Y):
        row = []
        for x in range(TILES_X):
            notation = LETTERS[x] + NUMBERS[y]
            tile = {
                'x': x,
                'y': y,
                'notation': notation,
                'pixel_x': BOARD_X_OFFSET + x * TILE_SIZE,
                'pixel_y': BOARD_Y_OFFSET + y * TILE_SIZE,
                'rect': Rect(
                    BOARD_X_OFFSET + x * TILE_SIZE,
                    BOARD_Y_OFFSET + y * TILE_SIZE,
                    TILE_SIZE,
                    TILE_SIZE
                ),
                'color': COLOR_LIGHT if (x + y) % 2 == 0 else COLOR_DARK,
                'occupied': None
            }
            row.append(tile)
        grid.append(row)
    print(f"tile.py initialized! Grid: {TILES_X}x{TILES_Y}, Tile size: {TILE_SIZE}px")

# ========== DRAW ============== #

def draw(screen):
    for row in grid:
        for tile in row:
            screen.draw.filled_rect(tile['rect'], tile['color'])

# ========== TILE ============== #

def get_tile(x, y):
    if 0 <= x < TILES_X and 0 <= y < TILES_Y:
        return grid[y][x]
    return None

def get_tile_by_notation(notation):
    if len(notation) != 2:
        return None
    letter = notation[0]
    number = notation[1]
    if letter in LETTERS and number in NUMBERS:
        x = LETTERS.index(letter)
        y = NUMBERS.index(number)
        return grid[y][x]
    return None

# ========== CONVERSIONS ============== #

def pixel_to_grid(pixel_x, pixel_y):
    grid_x = (pixel_x - BOARD_X_OFFSET) // TILE_SIZE
    grid_y = (pixel_y - BOARD_Y_OFFSET) // TILE_SIZE
    if 0 <= grid_x < TILES_X and 0 <= grid_y < TILES_Y:
        return (grid_x, grid_y)
    return None

def grid_to_pixel(grid_x, grid_y):
    pixel_x = BOARD_X_OFFSET + grid_x * TILE_SIZE + TILE_SIZE // 2
    pixel_y = BOARD_Y_OFFSET + grid_y * TILE_SIZE + TILE_SIZE // 2
    return (pixel_x, pixel_y)

def is_valid_position(x, y):
    return 0 <= x < TILES_X and 0 <= y < TILES_Y

# ========== HIGHLIGHT ============== #

def highlight_tile(screen, x, y, color=(255, 255, 0), thickness=1):
    tile = get_tile(x, y)
    if tile:
        screen.draw.rect(tile['rect'], color)
