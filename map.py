import numpy as np
from dataclasses import dataclass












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
    pass







_terrains = get_terrains()




def get_unique_terrains():
    pass

_unique_terrains = get_unique_terrains()






def init_map():
    x = getx() 
    y = gety() # implement...
    global _terrain = np.zeros((x, y), dtype=np.uint8)
    global _elevation = np.zeros((x, y), dtype=np.uint16)
    


    # implementtt map filling later...







def get_terrain(x, y):
    pass





    











