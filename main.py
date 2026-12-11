import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from score import Score
from gameover import GameOverScreen
from highscore import HighScore

def new_game(updatables):
    # Clear out everything from the previous game (every game object is in updatables)
    for sprite in updatables:
        sprite.kill()

    AsteroidField()
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    score = Score()
    return player, score

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Create groups
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Add player to the groups
    Player.containers = (updatables, drawables)
    Asteroid.containers = (asteroids, updatables, drawables)
    AsteroidField.containers = updatables
    Shot.containers = (shots, updatables, drawables)

    # Create objects
    player, score = new_game(updatables)
    high_score = HighScore()
    game_over_screen = GameOverScreen()
    game_over = False

    while True:
        for event in pygame.event.get():     # makes the window's close button work
            if event.type == pygame.QUIT:
                return
            if game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                player, score = new_game(updatables)
                game_over = False

        screen.fill("black")

        # Iterate over all drawables in the group and draw them
        for drawable in drawables:
            drawable.draw(screen)

        # Once the player has died, freeze the game and show the game over screen
        if game_over:
            game_over_screen.draw(screen, score.value, high_score)
            pygame.display.flip()
            clock.tick(60)
            continue

        # Draw the score last so it stays on top of everything else
        score.draw(screen)

        # Iterate over all updatables in the group and update them
        for updatable in updatables:
            updatable.update(dt)

        # Iterate over all asteroids in the group and check for collision with both player and shots
        for asteroid in asteroids:
            if asteroid.collision_check(player):
                game_over = True
                high_score.submit(score.value)
                break

            for shot in shots:
                if shot.collision_check(asteroid):
                    shot.kill()
                    score.add(asteroid.points())
                    asteroid.split()
                    break     # an asteroid can only be hit once
        
        pygame.display.flip()
        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000
        


# ensures the main() function is only called when this file is run directly, not when it's imported as a module
if __name__ == "__main__":
    main()