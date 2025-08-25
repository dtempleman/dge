from abc import abstractmethod
from dge import Renderer, register_system
from dge.ecs import System
from dge.ecs.entity import EntityManager
from dge.systems.components import Transform, Sprite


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
            self.render_buffer.append((sprite.val, transform.position))

    def render(self, renderer: Renderer):
        for sprite, position in self.render_buffer:
            renderer.render(sprite, position)
        self.render_buffer = []
