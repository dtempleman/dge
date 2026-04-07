from math import dist
from dge import register_system
from dge.ecs import System
from .components import RigidBody, CircleCollider, Transform
import numpy as np


@register_system()
class CollisionSystem(System):

    def update(self, delta: float):
        for entity, (collider, transform) in self.em.query(CircleCollider, Transform):
            for other, (o_collider, o_transform) in self.em.query(
                CircleCollider, Transform
            ):
                if entity != other:
                    distance = np.linalg.norm(collider.centre - o_collider.centre)

                    # print(f"{distance} > {collider.radius} + {o_collider.radius}")
                    if distance < collider.radius + o_collider.radius:

                        vec = (collider.centre - o_collider.centre) / np.linalg.norm(
                            collider.centre - o_collider.centre
                        )
                        transform.position += vec * o_collider.radius

                        vec = (o_collider.centre - collider.centre) / np.linalg.norm(
                            o_collider.centre - collider.centre
                        )
                        o_transform.position += vec * collider.radius
