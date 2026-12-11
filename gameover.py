import pygame
from constants import *

class GameOverScreen:
    def __init__(self):
        self.title_font = pygame.font.Font(None, GAME_OVER_TITLE_SIZE)
        self.score_font = pygame.font.Font(None, GAME_OVER_SCORE_SIZE)

        # A see-through black layer that dims the game so the text is easy to read
        self.overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.overlay.set_alpha(GAME_OVER_DIM)

    def draw(self, screen, final_score, high_score):
        screen.blit(self.overlay, (0, 0))

        center_x = SCREEN_WIDTH / 2
        center_y = SCREEN_HEIGHT / 2

        title = self.title_font.render("GAME OVER", True, "white")
        screen.blit(title, title.get_rect(center=(center_x, center_y - 40)))

        score = self.score_font.render(f"Final score: {final_score}", True, "white")
        screen.blit(score, score.get_rect(center=(center_x, center_y + 40)))

        if high_score.is_new:
            high_score_text = "New high score!"
        else:
            high_score_text = f"High score: {high_score.value}"
        high = self.score_font.render(high_score_text, True, "white")
        screen.blit(high, high.get_rect(center=(center_x, center_y + 90)))

        restart = self.score_font.render("Press R to restart", True, "white")
        screen.blit(restart, restart.get_rect(center=(center_x, center_y + 170)))
