from dge.ecs.system import SystemManager, System
from dge.ecs.entity import EntityManager, Entity
from dge.ecs.component import ComponentType
from collections import deque

# https://austinmorlan.com/posts/entity_component_system/


class ECS:
    def __init__(self):
        self.system_manager: SystemManager = SystemManager()
        self.entity_manager: EntityManager = EntityManager()
        self.destroy_buffer: deque = deque()

    def _destroy_entity(self, entity: Entity):
        self.entity_manager.destroy_entity(entity)

    def create_entity(self):
        return self.entity_manager.create_entity()

    def destroy_entity(self, entity: Entity):
        if entity not in self.destroy_buffer:
            self.destroy_buffer.append(entity)

    def flush_destroy_buffer(self):
        while len(self.destroy_buffer) > 0:
            self._destroy_entity(self.destroy_buffer.popleft())

    def register_component(self, component: type):
        self.entity_manager.register_component(component)

    def add_component(self, entity: Entity, component: object):
        self.entity_manager.add_component(entity, component)

    def remove_component(self, entity: Entity, component: type):
        self.entity_manager.remove_component(entity, component)

    def get_component(self, entity: Entity, component: type) -> object:
        return self.entity_manager.get_component(entity, component)

    def get_component_type(self, component: type) -> ComponentType:
        return self.entity_manager.get_component_type(component)

    def register_system(self, system: type) -> System:
        return self.system_manager.register_system(system, self.entity_manager)

    def query(self, *components: type):
        return self.entity_manager.query(*components)
