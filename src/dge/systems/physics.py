from dge import register_system
from dge.ecs import System
from .components import Transform, RigidBody


@register_system()
class PhysicsSystem(System):

    def update(self, delta: float):
        for entity, (transform, rigid_body) in self.em.query(Transform, RigidBody):
            transform.position += rigid_body.velocity
            rigid_body.velocity = rigid_body.velocity * rigid_body.acceleration
