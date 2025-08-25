from typing import Dict
from abc import ABC, abstractmethod

from dge.ecs.entity import EntityManager


class System(ABC):
    def __init__(self, entity_manager: EntityManager) -> None:
        self.em = entity_manager

    @abstractmethod
    def update(self, delta: float):
        pass


class SystemManager:
    def __init__(self):
        self.systems: Dict[str, System] = {}

    def register_system(self, system: type, entity_manager: EntityManager):
        if not issubclass(system, System):
            raise ValueError(
                f"Can only register system {system} as its not a subclasses of 'System'."
            )
        sys_name = system.__name__
        if sys_name in self.systems:
            raise ValueError(f"System: {sys_name} is already registered.")
        s = system(entity_manager)
        self.systems[sys_name] = s
        return self.systems[sys_name]
