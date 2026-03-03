import pygame

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Colors
NEON_BLUE = (0, 255, 255)
NEON_PINK = (255, 20, 147)
CYBER_YELLOW = (255, 211, 0)
BLACK = (10, 10, 15)
WHITE = (255, 255, 255)

PLAYER_DATA = {
    "speed": 7,
    "health": 100,
    "fire_rate": 250  # milliseconds
}

ENEMY_TEMPLATES = {
    "Scout": {"hp": 20, "speed": 3, "score": 100},
    "Hunter": {"hp": 50, "speed": 2, "score": 250},
    "Boss": {"hp": 500, "speed": 1, "score": 2000}
}