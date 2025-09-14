import pygame as py

py.init()
py.font.init()
WIDTH, HEIGHT = 800, 600
FPS = 60

screen = py.display.set_mode((WIDTH, HEIGHT))
clock = py.time.Clock()
py.display.set_caption("Game Template")

# === Colors ===
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BACKGROUND = (215, 215, 255)

def inRange(player):
    if player.y > 0 and player.y < HEIGHT - 40:
        return True
    else:
        return False