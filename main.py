import pygame as pyg

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main() -> None:
    print(f"Starting Asteroids with pygame version: {pyg.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pyg.init()
    screen: pyg.Surface = pyg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pyg.time.Clock()  # ruff: ignore
    dt: float = 0

    updatable = pyg.sprite.Group()
    drawable = pyg.sprite.Group()

    Player.containers = (updatable, drawable)

    player: Player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)

    while True:
        log_state()

        for event in pyg.event.get():
            if event.type == pyg.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen)
        pyg.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
