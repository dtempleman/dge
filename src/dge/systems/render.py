from abc import abstractmethod

from dge import Renderer, register_system
from dge.ecs import System
from dge.ecs.entity import EntityManager
from dge.systems.components import Transform, Sprite, CircleCollider
import numpy as np
import pygame


class RenderSystem(System):
    def __init__(self, entity_manager: EntityManager, layer: int = 0) -> None:
        super().__init__(entity_manager)
        self.layer = layer

    @abstractmethod
    def render(self, renderer: Renderer):
        pass


@register_system()
class SpriteRenderSystem(RenderSystem):
    def __init__(self, entity_manager: EntityManager) -> None:
        super().__init__(entity_manager)
        self.render_buffer = []

    def update(self, delta: float):

        for _, (transform, sprite) in self.em.query(Transform, Sprite):
            w, h = sprite.val.get_size()
            self.render_buffer.append(
                (
                    sprite.val,
                    transform.position - np.array([w / 2, h / 2, 0], dtype=float),
                )
            )

    def render(self, renderer: Renderer):
        for sprite, position in self.render_buffer:
            renderer.render(sprite, position)
        self.render_buffer = []


@register_system()
class ColliderRenderSystem(RenderSystem):
    def __init__(self, entity_manager: EntityManager) -> None:
        super().__init__(entity_manager)
        self.render_buffer = []

    def update(self, delta: float):
        # TODO: for somereason if you only have one component in a query if fails?
        for _, (collider, transform) in self.em.query(CircleCollider, Transform):

            surface = pygame.Surface(
                (collider.radius * 10, collider.radius * 10), pygame.SRCALPHA
            )
            w, h = surface.get_size()

            surface.fill((0, 0, 0, 0))
            pygame.draw.circle(
                surface,
                "red",
                (w / 2, h / 2),
                collider.radius * 1,
                2,
            )
            self.render_buffer.append(
                (
                    surface,
                    collider.centre - np.array([w / 2, h / 2, 0], dtype=float),
                )
            )

    def render(self, renderer: Renderer):
        for sprite, position in self.render_buffer:
            renderer.render(sprite, position)
        self.render_buffer = []
