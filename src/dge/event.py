import pygame


class DGEvent:
    def __init__(self) -> None:
        pass

    def check(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
