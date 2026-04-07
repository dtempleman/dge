import pygame
import numpy as np
import time
import random
import math


from dataclasses import dataclass


SCREEN_WIDTH, SCREEN_HEIGHT = 1500, 650


@dataclass
class Ice:
    screen_width: int
    screen_height: int
    _buffer: float = 0.05
    radius: int = 90
    colour: str = "white"

    def render(self, screen):
        self.buffer = self.screen_height * self._buffer
        pygame.draw.rect(
            screen,
            self.colour,
            (
                self.buffer / 2,
                (self.buffer / 2) + self.radius,
                self.screen_width - self.buffer,
                self.screen_height - self.buffer - self.radius * 2,
            ),
        )
        pygame.draw.rect(
            screen,
            self.colour,
            (
                (self.buffer / 2) + self.radius,
                self.buffer / 2,
                self.screen_width - self.buffer - self.radius * 2,
                self.screen_height - self.buffer,
            ),
        )
        offset = self.buffer / 2

        pygame.draw.circle(
            screen,
            self.colour,
            (offset + self.radius, offset + self.radius),
            self.radius,
        )
        pygame.draw.circle(
            screen,
            self.colour,
            (
                self.screen_width - offset - self.radius,
                self.screen_height - offset - self.radius,
            ),
            self.radius,
        )
        pygame.draw.circle(
            screen,
            self.colour,
            (self.screen_width - offset - self.radius, offset + self.radius),
            self.radius,
        )
        pygame.draw.circle(
            screen,
            self.colour,
            (offset + self.radius, self.screen_height - offset - self.radius),
            self.radius,
        )

        pygame.draw.circle(
            screen,
            "blue",
            (
                self.screen_width / 2,
                self.screen_height / 2,
            ),
            80,
        )
        pygame.draw.circle(
            screen,
            "white",
            (
                self.screen_width / 2,
                self.screen_height / 2,
            ),
            75,
        )

        # lines
        w = 15
        pygame.draw.rect(
            screen,
            "red",
            (
                (self.screen_width / 2) - w / 2,
                self.buffer / 2,
                w,
                self.screen_height - self.buffer,
            ),
        )
        w = 10
        pygame.draw.rect(
            screen,
            "blue",
            (
                (self.screen_width / 3) - w / 2,
                self.buffer / 2,
                w,
                self.screen_height - self.buffer,
            ),
        )
        pygame.draw.rect(
            screen,
            "blue",
            (
                (self.screen_width / 3 * 2) - w / 2,
                self.buffer / 2,
                w,
                self.screen_height - self.buffer,
            ),
        )
        w = 7
        buf = (self.screen_width - self.buffer) * 0.07
        pygame.draw.rect(
            screen,
            "red",
            (
                (self.buffer / 2) + buf - w / 2,
                self.buffer / 2,
                w,
                self.screen_height - self.buffer,
            ),
        )
        pygame.draw.rect(
            screen,
            "red",
            (
                self.screen_width - (self.buffer / 2) - buf - w / 2,
                self.buffer / 2,
                w,
                self.screen_height - self.buffer,
            ),
        )


@dataclass
class Puck:
    position: np.ndarray
    direction: np.ndarray
    velocity: float = 0
    size: int = 10
    friction: float = 0.05
    timer: float = 0
    colour: str = "black"

    def update(self):
        # self.random_shot()
        # move
        self.velocity = self.velocity - self.friction
        if self.velocity < 0:
            self.velocity = 0
        # self.position += self.direction * self.velocity

    def render(self, screen):
        pygame.draw.circle(screen, self.colour, self.position[:2], self.size)
        line_end = (
            self.position
            + (self.direction / np.linalg.norm(self.direction)) * self.size * 2
        )
        pygame.draw.line(
            screen,
            "red",
            self.position[:2],
            line_end[:2],
            3,
        )

    def shoot(self, dir, vel):
        self.direction = dir
        self.velocity = vel

    def random_shot(self):
        if self.velocity < self.friction:
            angle = random.uniform(0, 2 * math.pi)
            self.shoot(
                np.array([math.cos(angle), math.sin(angle), 0], dtype=float),
                random.randint(5, 25),
            )


# class Player:
#     def __init__(self, position, direction, colour="green") -> None:

#         self.position: np.ndarray = position
#         self.direction: np.ndarray = direction
#         self.has_puck: bool = False
#         self.velocity: float = 0
#         self.friction: float = 0.05
#         self.timer: float = 0
#         self.colour: str = colour
#         self.size: int = 20

#         self.collider = pygame.Rect(
#             self.position[0], self.position[1], self.size * 2, self.size * 2
#         )

#     def update(self, puck):
#         if self.has_puck:
#             angle = random.uniform(0, 2 * math.pi)
#             if random.randint(0, 1) == 1:
#                 puck.shoot(
#                     np.array([math.cos(angle), math.sin(angle), 0], dtype=float),
#                     random.randint(5, 25),
#                 )
#                 self.has_puck = False
#                 self.timer = time.time()
#             else:
#                 puck.position = self.position.copy()
#                 self.direction = np.array(
#                     [math.cos(angle), math.sin(angle), 0], dtype=float
#                 )
#         else:
#             dist = np.linalg.norm(self.position - puck.position)
#             if dist < 10:
#                 if time.time() - self.timer > 2:
#                     self.has_puck = True
#                     puck.position = self.position.copy()
#                     puck.velocity = 0
#                     puck.direction = self.direction.copy()
#             else:
#                 self.velocity = random.randint(2, 10)
#                 self.direction = (puck.position - self.position) / np.linalg.norm(
#                     puck.position - self.position
#                 )

#         self.velocity = self.velocity - self.friction
#         if self.velocity < 0:
#             self.velocity = 0
#         # self.position += self.direction * self.velocity

#     def render(self, screen, puck):
#         pygame.draw.rect(screen, "red", self.collider)
#         pygame.draw.circle(screen, self.colour, self.position[:2], self.size)
#         pygame.draw.line(
#             screen,
#             "red",
#             self.position[:2],
#             puck.position[:2],
#             3,
#         )

#     def move(self, pos):
#         self.position = pos
#         self.collider.center = pos[:2]


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.delta = 0
        self.fps = 1 / 60
        self.running = True

        self.puck = Puck(
            position=np.array([SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 0], dtype=float),
            direction=np.array([0, 0, 0], dtype=float),
        )
        self.ice = Ice(screen_height=SCREEN_HEIGHT, screen_width=SCREEN_WIDTH)

        self.players = [
            # Player(
            #     position=np.array(
            #         [SCREEN_WIDTH / 4, SCREEN_HEIGHT / 2, 0], dtype=float
            #     ),
            #     direction=np.array([0, 0, 0], dtype=float),
            # ),
            # Player(
            #     position=np.array(
            #         [SCREEN_WIDTH - (SCREEN_WIDTH / 4), SCREEN_HEIGHT / 2, 0],
            #         dtype=float,
            #     ),
            #     direction=np.array([0, 0, 0], dtype=float),
            #     colour="yellow",
            # ),
        ]

    def inputs(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        if time.time() - self.delta > self.fps:
            for player in self.players:
                player.update(self.puck)
            self.puck.update()
            self.collisions()
            self.delta = time.time()

    def render(self):
        self.screen.fill("grey")
        self.ice.render(self.screen)
        for player in self.players:
            player.render(self.screen, self.puck)
        self.puck.render(self.screen)
        pygame.display.update()

    def run(self):
        while self.running:
            self.inputs()
            self.update()
            self.render()

    def collisions(self):

        for a in self.players:
            for b in self.players:
                if a.colour != b.colour:
                    dist = np.linalg.norm(a.position - b.position)
                    if dist < (a.size + b.size) / 2:
                        a.direction = (b.position - a.position) / np.linalg.norm(
                            b.position - a.position
                        )
                    else:
                        a.move(a.position + a.direction * a.velocity)

        for ent in self.players + [self.puck]:
            if ent.position[0] >= SCREEN_WIDTH or ent.position[0] < 0:
                ent.direction = ent.direction * [-1, 1, 1]
            if ent.position[1] >= SCREEN_HEIGHT or ent.position[1] < 0:
                ent.direction = ent.direction * [1, -1, 1]
            ent.position += ent.direction * ent.velocity


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
