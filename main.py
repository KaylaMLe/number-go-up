import random
import pygame
from pygame.locals import *
import sys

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

display_surf = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
display_surf.fill(WHITE)
pygame.display.set_caption("Game")

FPS = 60
frame_clock = pygame.time.Clock()


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("assets/enemy.png")
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)

    def move(self):
        self.rect.move_ip(0, 10)

        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.top = 0
            self.rect.center = (random.randint(30, SCREEN_WIDTH - 30), 0)

    def draw(self, surface: pygame.Surface):
        surface.blit(self.image, self.rect)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        self.image = pygame.image.load("assets/player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)

    def update(self):
        pressed_keys = pygame.key.get_pressed()

        if self.rect.left > 0 and pressed_keys[K_LEFT]:
            self.rect.move_ip(-5, 0)

        if self.rect.right < SCREEN_WIDTH and pressed_keys[K_RIGHT]:
            self.rect.move_ip(5, 0)

    def draw(self, surface: pygame.Surface):
        surface.blit(self.image, self.rect)


player = Player()
enemy = Enemy()

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    player.update()
    enemy.move()

    display_surf.fill(WHITE)
    player.draw(display_surf)
    enemy.draw(display_surf)

    pygame.display.update()
    frame_clock.tick(FPS)
