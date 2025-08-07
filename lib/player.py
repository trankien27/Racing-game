import pygame
import config

class Player:
    def __init__(self, image_path, position):
        self.image = pygame.image.load(image_path).convert_alpha()
        self.rect = self.image.get_rect(midbottom=position)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def move(self, direction):
        if direction == "left" and self.rect.left > 20:
            self.rect.x -= config.CAR_SPEED
        elif direction == "right" and self.rect.right < config.WIDTH - 20:
            self.rect.x += config.CAR_SPEED