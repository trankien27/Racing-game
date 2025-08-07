import pygame
import config
import random

class Obstacle:
    def __init__(self, image_path):
        self.image = pygame.image.load(image_path).convert_alpha()
        # Random x within road bounds (60px margin)
        rand_x = random.randint(60, config.WIDTH - 60)
        self.rect = self.image.get_rect(midtop=(rand_x, -50))

    def update(self):
        self.rect.y += config.OBSTACLE_SPEED

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def is_off_screen(self):
        return self.rect.top > config.HEIGHT

    def update(self, speed):
        self.rect.y += speed