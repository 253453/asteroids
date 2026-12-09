
import pygame

import settings

from objects import Spaceship, Asteroid, Bullet, Explosion

import random

import math


def main():
    pygame.init()

    screen = pygame.display.set_mode(
        (settings.WIDTH, settings.HEIGHT)
    )
    pygame.display.set_caption(settings.WINDOW_TITLE)

    font = pygame.font.Font(None, 36)
    title_font = pygame.font.Font(None, 80)
    button_font = pygame.font.Font(None, 40)

    clock = pygame.time.Clock()
    running = True

    game_started = False
    game_over = False

    spaceship = Spaceship(
        settings.WIDTH // 2,
        settings.HEIGHT // 2
    )

    asteroids = []
    bullets = []
    explosions = []
    score = 0
    lives = settings.PLAYER_LIVES

    for i in range(settings.ASTEROID_COUNT):
        x = random.randint(0, settings.WIDTH)
        y = random.randint(0, settings.HEIGHT)

        asteroids.append(Asteroid(x, y))

    stars = []

    for i in range(70):
        stars.append({
            "x": random.randint(0, settings.WIDTH),
            "y": random.randint(0, settings.HEIGHT),
            "speed": random.uniform(0.3, 1.2),
            "size": random.randint(1, 2)
        })


    while running:
        start_button = pygame.Rect(
            settings.WIDTH // 2 - 100,
            settings.HEIGHT // 2 + 50,
            200,
            60
        )

        restart_button = pygame.Rect(
            settings.WIDTH // 2 - 100,
            settings.HEIGHT // 2 + 70,
            200,
            60
        )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not game_started and not game_over:
                    if start_button.collidepoint(event.pos):
                        game_started = True

                elif game_over:
                    if restart_button.collidepoint(event.pos):
                        score = 0
                        lives = settings.PLAYER_LIVES

                        spaceship = Spaceship(
                            settings.WIDTH // 2,
                            settings.HEIGHT // 2
                        )

                        asteroids = []
                        bullets = []
                        explosions = []

                        for i in range(settings.ASTEROID_COUNT):
                            x = random.randint(0, settings.WIDTH)
                            y = random.randint(0, settings.HEIGHT)
                            asteroids.append(Asteroid(x, y))

                        game_over = False
                        
                    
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

        for bullet in bullets[:]:
            for asteroid in asteroids[:]:
                distance = math.hypot(
                    bullet.x - asteroid.x,
                    bullet.y - asteroid.y
                )

                if distance < asteroid.radius + 3:
                    explosions.append(
                        Explosion(asteroid.x, asteroid.y)
                    )

                    bullets.remove(bullet)
                    asteroids.remove(asteroid)

                    score += settings.SCORE_PER_ASTEROID
                    break

        for asteroid in asteroids[:]:
            distance = math.hypot(
                spaceship.x - asteroid.x,
                spaceship.y - asteroid.y
            )

            if distance < spaceship.radius + asteroid.radius:
                lives -= 1

                spaceship.x = settings.WIDTH // 2
                spaceship.y = settings.HEIGHT // 2

                spaceship.speed_x = 0
                spaceship.speed_y = 0

                asteroids.remove(asteroid)
                break
       
        if lives <= 0:
            game_over = True

        for asteroid in asteroids:
            asteroid.update()

        for explosion in explosions[:]:
            explosion.update()

            if explosion.lifetime <= 0:
                explosions.remove(explosion)

        screen.fill(settings.BLACK)

        

        for star in stars:
            star["y"] += star["speed"]

            if star["y"] > settings.HEIGHT:
                star["y"] = 0
                star["x"] = random.randint(
                    0,
                    settings.WIDTH
                )

        for star in stars:
            pygame.draw.circle(
                screen,
                settings.WHITE,
                (int(star["x"]), int(star["y"])),
                star["size"]
            )

        if game_over:
            game_over_text = title_font.render(
                "GAME OVER",
                True,
                settings.GREEN
            )

            game_over_rect = game_over_text.get_rect(
                center=(
                    settings.WIDTH // 2,
                    settings.HEIGHT // 2
                )
            )

            screen.blit(game_over_text, game_over_rect)

            pygame.draw.rect(
                screen,
                settings.GREEN,
                restart_button,
                2
            )

            restart_text = button_font.render(
                "RESTART",
                True,
                settings.WHITE
            )

            restart_text_rect = restart_text.get_rect(
                center=restart_button.center
            )

            screen.blit(restart_text, restart_text_rect)

            pygame.display.flip()
            clock.tick(settings.FPS)
            continue

        if not game_started:
            title_text = title_font.render(
                "ASTEROIDS",
                True,
                settings.WHITE
            )

            title_rect = title_text.get_rect(
                center=(settings.WIDTH // 2, settings.HEIGHT // 2 - 50)
            )

            screen.blit(title_text, title_rect)

            pygame.draw.rect(
                screen,
                settings.GREEN,
                start_button,
                2
            )

            button_text = button_font.render(
                "START",
                True,
                settings.WHITE
            )

            button_rect = button_text.get_rect(
                center=start_button.center
            )

            screen.blit(button_text, button_rect)

            pygame.display.flip()
            clock.tick(settings.FPS)
            continue

        spaceship.draw(screen)

        score_text = font.render(
            f"Счёт: {score}",
            True,
            settings.WHITE
        )

        screen.blit(score_text, (20, 20))

        lives_text = font.render(
            f"Жизни: {lives}",
            True,
            settings.WHITE
        )

        screen.blit(lives_text, (20, 60))

        for bullet in bullets:
            bullet.draw(screen)

        for asteroid in asteroids:
            asteroid.draw(screen)

        for explosion in explosions:
            explosion.draw(screen)

        pygame.display.flip()

        clock.tick(settings.FPS)

        

    pygame.quit()


if __name__ == "__main__":
    main()
