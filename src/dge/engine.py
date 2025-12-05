from dge import registry, logger, DGWindow, DGEvent, DGClock
from dge.ecs import ECS
from dge.systems.render import RenderSystem


class GameState:
    def __init__(self) -> None:
        self.running = False


class DGEngine:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, window_width=512, window_height=512, fps=60, debug=False):
        self.state = GameState()
        self.debug = debug
        self.ecs = ECS()
        self._init_ecs()

        self.clock = DGClock(fps=fps)
        self.event = DGEvent()

        self.window = DGWindow(width=window_width, height=window_height)

    def _register_components(self):
        for component in registry.COMPONENT_REGISTRY:
            self.ecs.register_component(registry.COMPONENT_REGISTRY[component])

    def _register_systems(self):
        for system in registry.SYSTEMS_REGISTRY:
            self.ecs.register_system(registry.SYSTEMS_REGISTRY[system])

    def _init_ecs(self):
        self._register_components()
        self._register_systems()

    def update(self, delta):
        try:
            for system in self.ecs.system_manager.systems.values():
                system.update(delta)
            # time.sleep(1)
        except Exception as e:
            logger.log(str(e), log_level="ERROR")
            self.stop()

    def render(self):
        if not self.debug:
            self.window.clear()
            for system in self.ecs.system_manager.systems.values():
                if issubclass(type(system), RenderSystem):
                    system.render(self.window.game_canvus)
            self.window.update()

    def start(self):
        self.state.running = True

    def stop(self):
        self.state.running = False
        self.window.stop()

    def pause(self):
        self.state.running = False

    def win_con(self):
        return True

    def run(self):
        while self.state.running:
            self.event.check()
            self.update(self.clock.delta)
            self.render()
            self.ecs.flush_destroy_buffer()
            self.clock.tick()

            if self.win_con():
                self.stop()
