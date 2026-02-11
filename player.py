import pygame as pyg

from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_RADIUS, PLAYER_SPEED, PLAYER_TURN_SPEED


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation: float = 0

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
        keys: pyg.key.ScancodeWrapper = pyg.key.get_pressed()
        if keys[pyg.K_a]:
            self.rotate(-dt)
        if keys[pyg.K_d]:
            self.rotate(dt)
        if keys[pyg.K_w]:
            self.move(dt)
        if keys[pyg.K_s]:
            self.move(-dt)
