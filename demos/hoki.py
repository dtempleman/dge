from turtle import window_height, window_width

from matplotlib.pylab import rand
from dge import DGEngine, register_component, register_system, logger
from dge.canvus import Sprite
from dge.ecs import System
from dge.systems.components import Transform, RigidBody, CircleCollider
from dge.systems.render import RenderSystem

from dataclasses import dataclass
import random
import numpy as np
import time
import pygame


SPRITE_SIZE = 50

# 3 inchese
# 1020 inches
# 1/340


class Game(DGEngine):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.start_time = time.time()

    def init_entities(self):
        self.add_puck()
        self.add_puck()

    def win_con(self):
        return time.time() - self.start_time > 60

    def add_puck(self):
        puck = self.ecs.create_entity()

        puck_rad = int(self.window.height / 340) * 5
        puck_rad = 100
        surface = pygame.Surface((SPRITE_SIZE, SPRITE_SIZE), pygame.SRCALPHA)
        surface.fill((0, 0, 0, 0))
        pygame.draw.circle(
            surface,
            "black",
            (SPRITE_SIZE / 2, SPRITE_SIZE / 2),
            puck_rad,
        )
        self.ecs.add_component(puck, Sprite(val=surface))
        transform = Transform(
            position=np.array(
                [self.window.width / 2, self.window.height / 2, 0], dtype=float
            )
        )
        self.ecs.add_component(
            puck,
            transform,
        )

        v = np.array([random.random(), random.random(), 0], dtype=float)
        magnitude = np.linalg.norm(v)
        if magnitude == 0:
            unit_v = np.array([0, 0, 0])
        else:
            unit_v = v / magnitude
        self.ecs.add_component(
            puck,
            RigidBody(
                velocity=unit_v * 500,
            ),
        )

        self.ecs.add_component(
            puck, CircleCollider(radius=puck_rad, centre=transform.position)
        )


def main():
    ge = Game(window_width=1500, window_height=750)
    ge.init_entities()
    ge.start()
    ge.run()

    for log in logger.log_stack:
        print(log)


if __name__ == "__main__":
    main()
