from dge.game_loggers import GameLogger  # noqa: F401

logger = GameLogger()

from dge.renderer import Renderer  # noqa: F401,E402
from dge.registry import register_component, register_system  # noqa: F401,E402
from dge.canvus import DGCanvus  # noqa: F401,E402
from dge.window import DGWindow  # noqa: F401,E402
from dge.clock import DGClock  # noqa: F401,E402
from dge.event import DGEvent  # noqa: F401,E402

from dge.engine import DGEngine  # noqa: F401,E402
