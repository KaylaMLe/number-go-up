import pygame
from pygame.locals import *
import random
import sys
import time

from pygame.mixer_music import play


pygame.init()

# rgb color tuples
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

INC_SPEED = pygame.USEREVENT + 1

font = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 20)
game_over = font.render("Game Over", True, BLACK)

display_surf = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
display_surf.fill(WHITE)
pygame.display.set_caption("Game")

background = pygame.image.load("assets/street.png")

FPS = 60
frame_clock = pygame.time.Clock()


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("assets/enemy.png")
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)

    def move(self):
        global score
        self.rect.move_ip(0, 10)

        if self.rect.top > SCREEN_HEIGHT:
            score += 1
            self.rect.top = 0
            self.rect.center = (random.randint(30, SCREEN_WIDTH - 30), 0)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("assets/player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)

    def move(self):
        pressed_keys = pygame.key.get_pressed()

        if self.rect.left > 0 and pressed_keys[K_LEFT]:
            self.rect.move_ip(-5, 0)

        if self.rect.right < SCREEN_WIDTH and pressed_keys[K_RIGHT]:
            self.rect.move_ip(5, 0)


player = Player()
enemy = Enemy()

enemies = pygame.sprite.Group()
enemies.add(enemy)

all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(enemy)

pygame.time.set_timer(INC_SPEED, 1000)
speed = 5

score = 0

# game loop
while True:
    for event in pygame.event.get():
        if event.type == INC_SPEED:
            speed += 0.5
        elif event.type == QUIT:
            pygame.quit()
            sys.exit()

    display_surf.blit(background, (0, 0))
    scores = font_small.render(str(score), True, BLACK)
    display_surf.blit(scores, (10, 10))

    for entity in all_sprites:
        display_surf.blit(entity.image, entity.rect)
        entity.move()

    if pygame.sprite.spritecollideany(player, enemies):
        pygame.mixer.Sound("assets/crash.wav").play()
        time.sleep(0.5)

        display_surf.fill(RED)
        display_surf.blit(game_over, (30, 250))
        pygame.display.update()

        for entity in all_sprites:
            entity.kill()

        time.sleep(2)
        pygame.quit()
        sys.exit()

    pygame.display.update()
    frame_clock.tick(FPS)
