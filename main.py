
import pygame

import settings

from objects import Spaceship, Asteroid, Bullet

import random

import math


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
    bullets = []

    for i in range(settings.ASTEROID_COUNT):
        x = random.randint(0, settings.WIDTH)
        y = random.randint(0, settings.HEIGHT)

        asteroids.append(Asteroid(x, y))

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_SPACE
            ):
                angle_rad = math.radians(spaceship.angle)

                bullet_x = (
                    spaceship.x
                    + math.sin(angle_rad) * spaceship.radius
                )
                bullet_y = (
                    spaceship.y
                    - math.cos(angle_rad) * spaceship.radius
                )

                bullets.append(
                    Bullet(
                        bullet_x,
                        bullet_y,
                        spaceship.angle
                    )
                )
    
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            spaceship.rotate(-1)
        if keys[pygame.K_RIGHT]:
            spaceship.rotate(1)
        if keys[pygame.K_UP]:
            spaceship.accelerate()

        spaceship.update()

        for bullet in bullets[:]:
            bullet.update()

            if bullet.lifetime <= 0:
                bullets.remove(bullet)

        for asteroid in asteroids:
            asteroid.update()

        screen.fill(settings.BLACK)

        spaceship.draw(screen)

        for bullet in bullets:
            bullet.draw(screen)

        for asteroid in asteroids:
            asteroid.draw(screen)

        pygame.display.flip()

        clock.tick(settings.FPS)

        

    pygame.quit()


if __name__ == "__main__":
    main()
