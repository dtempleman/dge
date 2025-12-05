import pygame


class DGClock:
    def __init__(self, fps=60) -> None:
        self.clock = pygame.time.Clock()
        self.delta = 0
        self.fps = fps

    def tick(self):
        self.delta = self.clock.tick(self.fps)
