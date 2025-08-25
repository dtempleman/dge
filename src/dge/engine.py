from dge import registry, Renderer, logger
from dge.ecs import ECS
from dge.systems.render import RenderSystem

import time


class GameState:
    def __init__(self) -> None:
        self.running = False


class DGEngine:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self.state = GameState()

        self.ecs = ECS()
        self._init_ecs()

        self.renderer = Renderer(logger=logger)
        self._init_renderer()

    def _register_components(self):
        for component in registry.COMPONENT_REGISTRY:
            self.ecs.register_component(registry.COMPONENT_REGISTRY[component])

    def _register_systems(self):
        for system in registry.SYSTEMS_REGISTRY:
            self.ecs.register_system(registry.SYSTEMS_REGISTRY[system])

    def _init_ecs(self):
        self._register_components()
        self._register_systems()

    def _init_renderer(self):
        self.renderer.init()

    def update(self, delta):
        try:
            for system in self.ecs.system_manager.systems.values():
                system.update(delta)
                if issubclass(type(system), RenderSystem):
                    system.render(self.renderer)

            self.renderer.draw()
            time.sleep(1)
        except Exception:
            self.stop()

    def start(self):
        self.state.running = True

    def stop(self):
        self.state.running = False
        self.renderer.teardown()

    def pause(self):
        self.state.running = False

    def win_con(self):
        return True

    def run(self):
        delta = 0.0
        while self.state.running:
            start = time.time()
            self.update(delta)
            self.ecs.flush_destroy_buffer()
            end = time.time()
            delta = end - start
            if self.win_con():
                self.stop()
