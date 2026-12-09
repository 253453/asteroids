
import pygame

import settings

from objects import Spaceship, Asteroid

import random


def main():
    pygame.init()

    screen = pygame.display.set_mode(
        (settings.WIDTH, settings.HEIGHT)
    )
    pygame.display.set_caption(settings.WINDOW_TITLE)

    clock = pygame.time.Clock()
    running = True

    spaceship = Spaceship(
        settings.WIDTH // 2,
        settings.HEIGHT // 2
    )

    asteroids = []

    for i in range(settings.ASTEROID_COUNT):
        x = random.randint(0, settings.WIDTH)
        y = random.randint(0, settings.HEIGHT)

        asteroids.append(Asteroid(x, y))

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            spaceship.rotate(-1)
        if keys[pygame.K_RIGHT]:
            spaceship.rotate(1)
        if keys[pygame.K_UP]:
            spaceship.accelerate()

        spaceship.update()

        for asteroid in asteroids:
            asteroid.update()

        screen.fill(settings.BLACK)

        spaceship.draw(screen)

        for asteroid in asteroids:
            asteroid.draw(screen)

        pygame.display.flip()

        clock.tick(settings.FPS)

        

    pygame.quit()


if __name__ == "__main__":
    main()
