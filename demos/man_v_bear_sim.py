from dge import DGEngine, register_component, register_system, logger
from dge.canvus import Sprite
from dge.ecs import System
from dge.systems.components import Transform, RigidBody
from dge.systems.render import RenderSystem

from dataclasses import dataclass
import random
import numpy as np
import time
import pygame

SPRITE_SIZE = 50


@register_component()
@dataclass
class Health:
    hp: int
    max_hp: int


@register_component()
@dataclass
class Weapon:
    damage_max: int
    damage_min: int


@register_component()
@dataclass
class Name:
    name: str


@register_component()
@dataclass
class FrameCounter:
    count: int = 0
    limit: int = 1


@register_system()
class CombatSystem(System):

    def update(self, delta: float):
        for attacker, (wep, a_name, a_trans, a_frame) in self.em.query(
            Weapon, Name, Transform, FrameCounter
        ):
            for defender, (health, d_name, d_trans, d_frame) in self.em.query(
                Health, Name, Transform, FrameCounter
            ):
                if attacker == defender:
                    continue
                if not (a_trans.position == d_trans.position).all():
                    continue
                damage = random.randint(wep.damage_min, wep.damage_max)
                health.hp -= damage
                logger.log(
                    f"{a_name.name}({attacker}) has dealt {damage} damage to {d_name.name}({defender}) | {health.hp}/{health.max_hp}"
                )
                a_frame.count = 0


@register_system()
class DeathSystem(System):

    def update(self, delta: float):
        for entity, (health, name) in self.em.query(Health, Name):
            if health.hp <= 0:
                self.em.destroy_entity(entity)
                logger.log(f"{name.name}({entity}) has died")


@register_system()
class RandomMoveSystem(System):

    def update(self, delta: float):
        for _, (rigid_body, transform, frame_counter) in self.em.query(
            RigidBody, Transform, FrameCounter
        ):
            if frame_counter.count != 0:
                rigid_body.velocity = np.array([0, 0, 0])
            else:
                rigid_body.velocity = np.array(
                    [
                        random.randint(-1, 1) * SPRITE_SIZE,
                        random.randint(-1, 1) * SPRITE_SIZE,
                        0,
                    ]
                )

            frame_counter.count = (frame_counter.count + 1) % frame_counter.limit

            for a in range(len(transform.position)):
                if transform.position[a] > 500:
                    rigid_body.velocity[a] = -1 * SPRITE_SIZE
                elif transform.position[a] < 1:
                    rigid_body.velocity[a] = SPRITE_SIZE


@register_system()
class StatsRenderSystem(RenderSystem):
    def __init__(self, entity_manager) -> None:
        super().__init__(entity_manager)
        self.render_buffer = []
        pygame.font.init()
        self.type = "Ariel"
        self.font_size = 32
        self.font = pygame.font.SysFont(self.type, self.font_size)

    def update(self, delta: float):

        for _, (name, health) in self.em.query(Name, Health):
            self.render_buffer.append(f"{name.name}: {health.hp}/{health.max_hp}")

    def render(self, renderer):
        for i, log in enumerate(self.render_buffer):
            text_surface = self.font.render(log, False, (0, 0, 0))
            renderer.render(text_surface, (0, i * self.font_size))
        self.render_buffer = []


class Game(DGEngine):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.start_time = time.time()

    def init_entities(self):
        man = self.ecs.create_entity()
        self.ecs.add_component(man, Health(hp=10, max_hp=10))
        self.ecs.add_component(man, Weapon(damage_max=7, damage_min=4))
        self.ecs.add_component(man, Name(name="a man"))
        man_sprite = pygame.Surface((SPRITE_SIZE, SPRITE_SIZE))
        man_sprite.fill("blue")
        self.ecs.add_component(man, Sprite(val=man_sprite))
        self.ecs.add_component(man, Transform())
        self.ecs.add_component(man, FrameCounter(limit=15))
        self.ecs.add_component(man, RigidBody(velocity=np.array([0, 0, 0])))

        bear = self.ecs.create_entity()
        self.ecs.add_component(bear, Health(hp=20, max_hp=20))
        self.ecs.add_component(bear, Weapon(damage_max=6, damage_min=0))
        self.ecs.add_component(bear, Name(name="a bear"))
        bear_sprite = pygame.Surface((SPRITE_SIZE, SPRITE_SIZE))
        bear_sprite.fill("red")
        self.ecs.add_component(bear, Sprite(val=bear_sprite))
        self.ecs.add_component(bear, Transform())
        self.ecs.add_component(bear, FrameCounter(limit=10))
        self.ecs.add_component(bear, RigidBody(velocity=np.array([0, 0, 0])))

    def win_con(self):
        return (time.time() - self.start_time > 30) or (
            self.ecs.entity_manager.living_entity_count < 2
        )


def main():
    ge = Game()
    ge.init_entities()
    ge.start()
    ge.run()

    for log in logger.log_stack:
        print(log)


if __name__ == "__main__":
    main()
