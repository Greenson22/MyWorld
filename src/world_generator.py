# world_generator.py

import noise
import numpy as np
# Impor semua konfigurasi dari file config.py
from config import *

def generate_world():
    """Menghasilkan data dunia menggunakan Perlin Noise."""
    world_data = np.zeros((WORLD_WIDTH, WORLD_HEIGHT))

    for x in range(WORLD_WIDTH):
        for y in range(WORLD_HEIGHT):
            nx = x / SCALE
            ny = y / SCALE
            
            # Noise untuk ketinggian
            elevation_value = noise.pnoise2(nx, ny, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED)
            
            # Noise untuk bioma (dengan offset)
            biome_value = noise.pnoise2(nx + 10, ny + 10, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED + 1)

            if elevation_value < WATER_LEVEL:
                if elevation_value < WATER_LEVEL - 0.4:
                    world_data[x][y] = 0  # OCEAN
                else:
                    world_data[x][y] = 1  # WATER
            elif elevation_value < BEACH_LEVEL:
                world_data[x][y] = 2 # BEACH
            else: # Daratan
                if biome_value > FOREST_THRESHOLD:
                    world_data[x][y] = 3  # FOREST
                else:
                    world_data[x][y] = 4  # GRASSLAND

    return world_data