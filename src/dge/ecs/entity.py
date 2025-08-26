from typing import List
from collections import deque

from dge.ecs import Entity, Signature, ComponentType
from dge.ecs.component import ComponentManager
from dge.ecs.utils.constants import MAX_COMPONENTS, MAX_ENTITIES


class EntityManager:
    def __init__(self):
        self.living_entities: List[Entity] = []

        self.signature_entity_map: List[Signature] = [
            Signature(MAX_COMPONENTS) for _ in range(MAX_ENTITIES)
        ]

        self.available_entity_ids: deque = deque()
        self.available_entity_ids.extend([Entity(i) for i in range(0, MAX_ENTITIES)])

        self.cm = ComponentManager()

    @property
    def living_entity_count(self):
        return len(self.living_entities)

    def _validate_entity(self, entity: Entity):
        if entity > MAX_ENTITIES:
            raise ValueError

    def _update_signature(self, entity: Entity, component: type, on: bool = True):
        signature = self.get_signature(entity)
        component_type = self.cm.get_component_type(component)
        signature[int(component_type)] = on
        self.set_signature(entity, signature)

    def register_component(self, component: type):
        self.cm.register_component(component)

    def add_component(self, entity: Entity, component: object):
        self.cm.add_component(entity, component)
        self._update_signature(entity, type(component))

    def remove_component(self, entity: Entity, component: object):
        self.cm.remove_component(entity, type(component))
        self._update_signature(entity, type(component), on=False)

    def get_component(self, entity: Entity, component: type) -> object:
        return self.cm.get_component_array(component).get_data(entity)

    def get_component_type(self, component: type) -> ComponentType:
        return self.cm.get_component_type(component)

    def create_entity(self) -> Entity:
        if self.living_entity_count < MAX_ENTITIES:
            eid: Entity = self.available_entity_ids.popleft()
            self.living_entities.append(eid)
            return eid
        raise ValueError

    def destroy_entity(self, entity: Entity) -> None:
        self._validate_entity(entity)
        self.signature_entity_map[entity].setall(0)
        self.available_entity_ids.append(entity)
        self.living_entities.remove(entity)
        self.cm.entity_destroyed(entity)

    def get_signature(self, entity: Entity) -> Signature:
        self._validate_entity(entity)
        return self.signature_entity_map[entity]

    def set_signature(self, entity: Entity, signature: Signature) -> None:
        self._validate_entity(entity)
        self.signature_entity_map[entity] = signature

    def get_query_bundle(self, entity, *components):
        comps = []
        for component in components:
            comps.append(self.cm.get_component_array(component).get_data(entity))
        return entity, tuple(comps)

    def entities_with_signature(self, signature: Signature):
        return [
            Entity(entity)
            for entity in self.living_entities
            if (self.signature_entity_map[entity] & signature) == signature
        ]

    def query(self, *components: type):

        signature = Signature(MAX_COMPONENTS)
        for component in components:
            comp_type = self.cm.get_component_type(component)
            signature[comp_type] = True

        return [
            self.get_query_bundle(e, *components)
            for e in self.entities_with_signature(signature)
        ]
