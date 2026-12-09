
import pygame

import settings


def main():
    pygame.init()

    screen = pygame.display.set_mode(
        (settings.WIDTH, settings.HEIGHT)
    )
    pygame.display.set_caption(settings.WINDOW_TITLE)

    clock = pygame.time.Clock()
    running = True

    while running:
        # Обрабатываем события
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(settings.BLACK)

        pygame.display.flip()

        clock.tick(settings.FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
