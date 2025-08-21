# src/world/generation.py

import noise
import numpy as np
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT
from config.world_config import *

def generate_world():
    """Menghasilkan data dunia menggunakan Perlin Noise dengan bioma gunung."""
    world_data = np.zeros((WORLD_WIDTH, WORLD_HEIGHT))

    for x in range(WORLD_WIDTH):
        for y in range(WORLD_HEIGHT):
            nx = x / SCALE
            ny = y / SCALE
            
            elevation_value = noise.pnoise2(nx, ny, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED)
            biome_value = noise.pnoise2(nx + 10, ny + 10, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED + 1)

            if elevation_value < WATER_LEVEL:
                if elevation_value < WATER_LEVEL - 0.4:
                    world_data[x][y] = 0 # OCEAN
                else:
                    world_data[x][y] = 1 # WATER
            elif elevation_value < BEACH_LEVEL:
                world_data[x][y] = 2 # BEACH
            elif elevation_value < MOUNTAIN_LEVEL:
                if biome_value > FOREST_THRESHOLD:
                    world_data[x][y] = 3 # FOREST
                else:
                    world_data[x][y] = 4 # GRASSLAND
            else:
                if elevation_value < MOUNTAIN_MIDDLE_LEVEL:
                    world_data[x][y] = 5 # MOUNTAIN_LOWER
                elif elevation_value < MOUNTAIN_UPPER_LEVEL:
                    world_data[x][y] = 6 # MOUNTAIN_MIDDLE
                elif elevation_value < MOUNTAIN_PEAK_LEVEL:
                    world_data[x][y] = 7 # MOUNTAIN_UPPER
                else:
                    world_data[x][y] = 8 # MOUNTAIN_PEAK
    
    return world_data