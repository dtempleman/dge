import numpy as np
from bitarray import bitarray

Entity = np.uint32
Signature = bitarray
ComponentType = np.uint32

from dge.ecs.ecs import ECS  # noqa: F401,E402
from dge.ecs.entity import EntityManager  # noqa: F401,E402
from dge.ecs.component import ComponentManager  # noqa: F401,E402
from dge.ecs.system import System, SystemManager  # noqa: F401,E402
