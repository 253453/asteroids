
import math

import pygame

import settings


class Spaceship:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0
        self.speed_x = 0
        self.speed_y = 0

        self.radius = 20

    def rotate(self, direction):
        self.angle += direction * settings.PLAYER_ROTATION_SPEED

    def accelerate(self):
        angle_rad = math.radians(self.angle)

        self.speed_x += (
            math.sin(angle_rad) * settings.PLAYER_SPEED
        )
        self.speed_y -= (
            math.cos(angle_rad) * settings.PLAYER_SPEED
        )

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y

        self.speed_x *= settings.PLAYER_FRICTION
        self.speed_y *= settings.PLAYER_FRICTION

        self.x %= settings.WIDTH
        self.y %= settings.HEIGHT

    def draw(self, screen):
        points = [
            (0, -self.radius),
            (-self.radius // 2, self.radius),
            (self.radius // 2, self.radius)
        ]

        angle_rad = math.radians(self.angle)
        rotated_points = []

        for x, y in points:
            rotated_x = (
                x * math.cos(angle_rad)
                - y * math.sin(angle_rad)
            )
            rotated_y = (
                x * math.sin(angle_rad)
                + y * math.cos(angle_rad)
            )

            rotated_points.append((
                self.x + rotated_x,
                self.y + rotated_y
            ))

        pygame.draw.polygon(
            screen,
            settings.WHITE,
            rotated_points,
            2
        )
