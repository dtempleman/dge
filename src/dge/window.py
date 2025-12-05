import pygame
from dge import DGCanvus


class DGWindow:

    def __init__(self, width=512, height=512, title="dge") -> None:
        pygame.init()

        self.width: int = width
        self.height: int = height
        self.window = pygame.display.set_mode((self.width, self.height))

        self.title = title
        pygame.display.set_caption(self.title)

        self.background = []

        self.game_canvus = DGCanvus(self.width, int(self.height * 0.7), 0, 0)
        self.log_canvus = DGCanvus(
            self.width, int(self.height * 0.3), 0, int(self.height * 0.7), fill="blue"
        )

        self.add_canvus(self.game_canvus)
        self.add_canvus(self.log_canvus)

    def add_canvus(self, canvus: DGCanvus):
        self.background.append(canvus)

    def draw_canvus(self, canvus):
        self.window.blit(canvus.canvus, (canvus.x, canvus.y))

    def update(self):
        self.window.fill("black")
        for canvus in self.background:
            self.draw_canvus(canvus)
        pygame.display.update()

    def stop(self):
        pygame.quit()

    def clear(self):
        for canvus in self.background:
            canvus.clear()
