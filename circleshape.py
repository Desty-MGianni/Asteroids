import pygame as pyg


# Base class for game objects
class CircleShape(pyg.sprite.Sprite):

    def __init__(self, x: float, y: float, radius: int) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position: pyg.Vector2 = pyg.Vector2(x, y)
        self.velocity: pyg.Vector2 = pyg.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pyg.Surface):
        # must override
        pass

    def update(self, dt: float):
        # must override
        pass
