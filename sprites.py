import pygame
import random
import math
from settings import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, color):
        super().__init__()
        self.image = pygame.Surface((4, 15))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 10 * direction

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
            self.kill()

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 40))
        self.image.fill(NEON_BLUE)
        self.rect = self.image.get_rect(midbottom=(SCREEN_WIDTH//2, SCREEN_HEIGHT - 20))
        self.hp = PLAYER_DATA["health"]
        self.last_shot = 0

    def update(self, keys, bullets):
        if keys[pygame.K_a] and self.rect.left > 0: self.rect.x -= PLAYER_DATA["speed"]
        if keys[pygame.K_d] and self.rect.right < SCREEN_WIDTH: self.rect.x += PLAYER_DATA["speed"]
        if keys[pygame.K_w] and self.rect.top > 0: self.rect.y -= PLAYER_DATA["speed"]
        if keys[pygame.K_s] and self.rect.bottom < SCREEN_HEIGHT: self.rect.y += PLAYER_DATA["speed"]

        if keys[pygame.K_SPACE]:
            now = pygame.time.get_ticks()
            if now - self.last_shot > PLAYER_DATA["fire_rate"]:
                bullets.add(Projectile(self.rect.centerx, self.rect.top, -1, NEON_BLUE))
                self.last_shot = now

class Enemy(pygame.sprite.Sprite):
    def __init__(self, type_name):
        super().__init__()
        data = ENEMY_TEMPLATES[type_name]
        self.image = pygame.Surface((40, 40))
        self.image.fill(NEON_PINK)
        self.rect = self.image.get_rect(center=(random.randint(50, SCREEN_WIDTH-50), -50))
        self.hp = data["hp"]
        self.speed = data["speed"]
        self.score_value = data["score"]

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()