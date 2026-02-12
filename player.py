import pygame as pyg

from circleshape import CircleShape
from constants import (
    LINE_WIDTH,
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    PLAYER_SHOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
    SHOT_RADIUS,
)
from shot import Shot


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation: float = 0
        self.cooldown: float = 0

    def triangle(self) -> list[pyg.Vector2]:
        forward: pyg.Vector2 = pyg.Vector2(0, 1).rotate(self.rotation)
        right: pyg.Vector2 = (
            pyg.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        )

        a: pyg.Vector2 = self.position + forward * self.radius
        b: pyg.Vector2 = self.position - forward * self.radius - right
        c: pyg.Vector2 = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pyg.Surface) -> None:
        pyg.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        unit_vector: pyg.Vector2 = pyg.Vector2(0, 1)
        rotated_vector: pyg.Vector2 = unit_vector.rotate(self.rotation)
        move_vector: pyg.Vector2 = rotated_vector * (PLAYER_SPEED * dt)
        self.position += move_vector

    def update(self, dt: float):
        self.cooldown -= dt
        keys: pyg.key.ScancodeWrapper = pyg.key.get_pressed()
        if keys[pyg.K_a]:
            self.rotate(-dt)
        if keys[pyg.K_d]:
            self.rotate(dt)
        if keys[pyg.K_w]:
            self.move(dt)
        if keys[pyg.K_s]:
            self.move(-dt)
        if keys[pyg.K_SPACE]:
            self.shoot()

    def shoot(self) -> None:
        if self.cooldown > 0:
            return
        self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot: Shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = (pyg.Vector2(0, 1).rotate(self.rotation)) * PLAYER_SHOT_SPEED
