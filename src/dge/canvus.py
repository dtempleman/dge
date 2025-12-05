import pygame
from dge import register_component

from dataclasses import dataclass


@register_component()
@dataclass
class Sprite:
    val: pygame.Surface


class DGCanvus:
    def __init__(self, width, height, x, y, fill="white") -> None:
        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.fill = fill

        self.create()
        self.clear()

    def create(self):
        self.canvus = pygame.Surface((self.width, self.height))

    def render(self, image, pos):
        self.canvus.blit(image, (int(pos[0]), int(pos[1])))

    def clear(self):
        self.canvus.fill(self.fill)
