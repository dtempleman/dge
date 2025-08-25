from dge import DGEngine, register_component, register_system, logger
from dge.ecs import System
from dge.systems.components import Sprite, Transform, RigidBody

from dataclasses import dataclass
import random
import numpy as np
import time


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


@register_system()
class CombatSystem(System):

    def update(self, delta: float):
        for attacker, (wep, a_name, a_trans) in self.em.query(Weapon, Name, Transform):
            for defender, (health, d_name, d_trans) in self.em.query(
                Health, Name, Transform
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
        for _, (rigid_body, transform) in self.em.query(RigidBody, Transform):
            rigid_body.velocity = np.array(
                [
                    random.randint(-1, 1),
                    random.randint(-1, 1),
                    0,
                ]
            )

            for a in range(len(transform.position)):
                if transform.position[a] > 5:
                    rigid_body.velocity[a] = -1
                elif transform.position[a] < 1:
                    rigid_body.velocity[a] = 1


class Game(DGEngine):
    def __init__(self):
        super().__init__()
        self.start_time = time.time()

    def init_entities(self):
        man = self.ecs.create_entity()
        self.ecs.add_component(man, Health(hp=10, max_hp=10))
        self.ecs.add_component(man, Weapon(damage_max=7, damage_min=4))
        self.ecs.add_component(man, Name(name="a man"))
        self.ecs.add_component(man, Sprite(val="m"))
        self.ecs.add_component(man, Transform())
        self.ecs.add_component(man, RigidBody(velocity=np.array([0, 0, 0])))

        bear = self.ecs.create_entity()
        self.ecs.add_component(bear, Health(hp=20, max_hp=20))
        self.ecs.add_component(bear, Weapon(damage_max=6, damage_min=0))
        self.ecs.add_component(bear, Name(name="a bear"))
        self.ecs.add_component(bear, Sprite(val="B"))
        self.ecs.add_component(bear, Transform())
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
