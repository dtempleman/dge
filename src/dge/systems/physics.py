from dge import register_system
from dge.ecs import System
from .components import Transform, RigidBody
import numpy as np


@register_system()
class PhysicsSystem(System):

    def update(self, delta: float):
        for entity, (transform, rigid_body) in self.em.query(Transform, RigidBody):
            transform.position += rigid_body.velocity * delta


@register_system()
class BoarderCollisionSystem(System):

    def update(self, delta: float):
        for entity, (transform, rigid_body) in self.em.query(Transform, RigidBody):
            if transform.position[0] < 50:
                rigid_body.velocity[0] = np.abs(rigid_body.velocity[0])

            elif transform.position[0] > 1450:
                rigid_body.velocity[0] = np.abs(rigid_body.velocity[0]) * -1

            if transform.position[1] < 25:
                rigid_body.velocity[1] = np.abs(rigid_body.velocity[1])

            elif transform.position[1] > 725:
                rigid_body.velocity[1] = np.abs(rigid_body.velocity[1]) * -1
