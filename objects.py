
import math

import pygame

import settings

import random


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


class Asteroid:

    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.radius = random.randint(20, 45)

        self.speed_x = random.uniform(
            -settings.ASTEROID_MAX_SPEED,
            settings.ASTEROID_MAX_SPEED
        )

        self.speed_y = random.uniform(
            -settings.ASTEROID_MAX_SPEED,
            settings.ASTEROID_MAX_SPEED
        )

        self.angle = 0
        self.rotation_speed = random.uniform(-2, 2)

        self.points = []

        for _ in range(10):
            distance = random.uniform(
                self.radius * 0.7,
                self.radius
            )
            self.points.append(distance)

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y

        self.angle += self.rotation_speed

        self.x %= settings.WIDTH
        self.y %= settings.HEIGHT

    def draw(self, screen):
        rotated_points = []

        for i, distance in enumerate(self.points):
            angle = math.radians(
                self.angle + i * 360 / len(self.points)
            )

            point_x = self.x + math.cos(angle) * distance
            point_y = self.y + math.sin(angle) * distance

            rotated_points.append((point_x, point_y))

        pygame.draw.polygon(
            screen,
            settings.WHITE,
            rotated_points,
            2
        )



class Bullet:

    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle

        angle_rad = math.radians(angle)

        self.speed_x = (
            math.sin(angle_rad) * settings.BULLET_SPEED
        )
        self.speed_y = (
            -math.cos(angle_rad) * settings.BULLET_SPEED
        )

        self.lifetime = settings.BULLET_LIFETIME

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y

        self.x %= settings.WIDTH
        self.y %= settings.HEIGHT

        self.lifetime -= 1

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            settings.GREEN,
            (int(self.x), int(self.y)),
            3
        )



class Explosion:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 5
        self.max_radius = 40
        self.lifetime = 20

    def update(self):
        self.radius += 2
        self.lifetime -= 1

    def draw(self, screen):
        if self.lifetime > 0:
            pygame.draw.circle(
                screen,
                settings.GREEN,
                (int(self.x), int(self.y)),
                self.radius,
                2
            )
