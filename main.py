import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
import sys

updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
shots = pygame.sprite.Group()
Shot.containers = (shots, updatable, drawable)
Asteroid.containers = (asteroids, updatable, drawable)
Player.containers = (updatable, drawable)
AsteroidField.containers = (updatable)

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)
    asteroidfield = AsteroidField()
    while True:
        result = clock.tick(60)
        dt = result/1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for roid in asteroids:
            if player.check_collision(roid):
                print("Game over!")
                sys.exit()
        for roid in asteroids:
            for bullet in shots:
                if bullet.check_collision(roid):
                    bullet.kill()
                    roid.split()
        screen.fill("black")
        for draws in drawable:
            draws.draw(screen)
        pygame.display.flip()  # Then show everything
        


if __name__ == "__main__":
    main()
