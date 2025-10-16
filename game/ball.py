import pygame
import random
import os

# Initialize mixer early
pygame.mixer.init()

# Load sound effects
BASE_DIR = os.path.dirname(__file__)
SOUND_DIR = os.path.join(BASE_DIR, "sounds")

paddle_hit_sound = pygame.mixer.Sound(os.path.join(SOUND_DIR, "paddle_hit.wav"))
wall_bounce_sound = pygame.mixer.Sound(os.path.join(SOUND_DIR, "wall_bounce.wav"))
score_sound = pygame.mixer.Sound(os.path.join(SOUND_DIR, "score.wav"))


class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self, player=None, ai=None):
        # Move ball
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top/bottom walls
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            wall_bounce_sound.play()

        # Check paddle collisions immediately after moving
        if player and ai:
            self.check_collision(player, ai)

    def check_collision(self, player, ai):
        ball_rect = self.rect()

        if ball_rect.colliderect(player.rect()):
            self.x = player.x + player.width
            self.velocity_x *= -1
            paddle_hit_sound.play()

        elif ball_rect.colliderect(ai.rect()):
            self.x = ai.x - self.width
            self.velocity_x *= -1
            paddle_hit_sound.play()

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])
        score_sound.play()

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
