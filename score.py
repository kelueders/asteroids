import pygame
from constants import *

class Score:
    def __init__(self):
        self.value = 0
        self.font = pygame.font.Font(None, SCORE_FONT_SIZE)

    def add(self, points):
        self.value += points

    def draw(self, screen):
        text = self.font.render(f"Score: {self.value}", True, "white")
        screen.blit(text, SCORE_POSITION)
