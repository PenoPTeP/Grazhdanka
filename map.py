
import numpy as np
from dataclasses import dataclass


__all__ = [
    "Terrain",
    "UniqueTerrain",
    "get_terrains",
    "get_unique_terrains",
    "init_map",
    "get_terrain",
    "get_elevation",
]


@dataclass
class Terrain:
    id: int
    name: str
    mov_modifier: float
    vis_modifier: float
    conceal_modifier: float
    initiative_modifier: float
    atk_modifier: float
    defs_modifier: float


@dataclass
class UniqueTerrain(Terrain):
    elevation: int
    owner_id: int | None = None


def get_terrains():
    # TODO: Define predefined terrain types.
    return {}


_terrains = get_terrains()


def get_unique_terrains():
    # TODO: Define unique terrain instances.
    return {}


_unique_terrains = get_unique_terrains()


_terrain = None
_elevation = None


def init_map():
    global _terrain, _elevation

    x = getx()  # TODO: Define map width in cells.
    y = gety()  # TODO: Define map height in cells.

    _terrain = np.zeros((y, x), dtype=np.uint8)
    _elevation = np.zeros((y, x), dtype=np.uint16)

    # TODO: Fill map later.


def get_terrain(x, y):
    terrain_id = int(_terrain[y, x])

    if terrain_id == 7:
        unique_id = int(_elevation[y, x])
        return _unique_terrains[unique_id]

    return _terrains[terrain_id]


def get_elevation(x, y):
    terrain_id = int(_terrain[y, x])

    if terrain_id == 7:
        unique_id = int(_elevation[y, x])
        return _unique_terrains[unique_id].elevation

    return int(_elevation[y, x])
