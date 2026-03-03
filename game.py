import pygame
from settings import *
from sprites import Player, Enemy, Projectile

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 24)
        self.reset()

    def reset(self):
        self.player = Player()
        self.all_sprites = pygame.sprite.Group(self.player)
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()
        self.score = 0
        self.running = True

    def spawn_enemy(self):
        if len(self.enemies) < 5:
            enemy = Enemy("Scout")
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)

    def handle_collisions(self):
        # Bullets hitting enemies
        hits = pygame.sprite.groupcollide(self.enemies, self.bullets, True, True)
        for hit in hits:
            self.score += hit.score_value

        # Player hitting enemies
        if pygame.sprite.spritecollide(self.player, self.enemies, True):
            self.player.hp -= 20
            if self.player.hp <= 0:
                self.running = False

    def draw_hud(self):
        score_surf = self.font.render(f"Score: {self.score}", True, WHITE)
        hp_surf = self.font.render(f"HP: {self.player.hp}", True, NEON_PINK)
        self.screen.blit(score_surf, (20, 20))
        self.screen.blit(hp_surf, (20, 50))

    def run(self):
        while self.running:
            keys = pygame.key.get_pressed()
            # FIX: Changed 'get_pressed()' to 'get()'
            for event in pygame.event.get(): 
                if event.type == pygame.QUIT:
                    return "QUIT"

            self.spawn_enemy()
            self.player.update(keys, self.bullets)
            self.bullets.update()
            self.enemies.update()
            self.handle_collisions()

            self.screen.fill(BLACK)
            self.all_sprites.add(self.bullets)
            self.all_sprites.draw(self.screen)
            self.draw_hud()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        return "GAMEOVER"