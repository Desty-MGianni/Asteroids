import sys

import pygame as pyg

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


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
    asteroids = pyg.sprite.Group()
    shots = pyg.sprite.Group()

    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (asteroids, updatable, drawable)

    player: Player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    asteroid_field: AsteroidField = AsteroidField()

    while True:
        log_state()

        for event in pyg.event.get():
            if event.type == pyg.QUIT:
                return

        screen.fill("black")

        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collide_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collide_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        for sprite in drawable:
            sprite.draw(screen)

        pyg.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
