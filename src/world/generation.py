# src/world/generation.py

import noise
import numpy as np
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT
from config.world_config import *

def generate_world():
    """
    Menghasilkan data dunia menggunakan petak 6x6 dengan detail internal.
    Setiap tile akan menyimpan tuple (biome_id, color_variation_id).
    """
    # Gunakan dtype=object untuk menyimpan tuple
    world_data = np.zeros((WORLD_WIDTH, WORLD_HEIGHT), dtype=object)
    
    # Noise utama untuk menentukan bioma dasar per petak
    for chunk_x in range(0, WORLD_WIDTH, CHUNK_SIZE):
        for chunk_y in range(0, WORLD_HEIGHT, CHUNK_SIZE):
            
            # Tentukan bioma dasar untuk petak ini dari titik tengahnya
            mid_x, mid_y = chunk_x + CHUNK_SIZE // 2, chunk_y + CHUNK_SIZE // 2
            nx_main = mid_x / SCALE
            ny_main = mid_y / SCALE
            
            elevation_value = noise.pnoise2(nx_main, ny_main, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED)
            biome_value = noise.pnoise2(nx_main + 10, ny_main + 10, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED + 1)
            
            base_biome_id = 0
            if elevation_value < WATER_LEVEL:
                base_biome_id = 0 if elevation_value < WATER_LEVEL - 0.4 else 1
            elif elevation_value < BEACH_LEVEL:
                base_biome_id = 2
            elif elevation_value < MOUNTAIN_LEVEL:
                base_biome_id = 3 if biome_value > FOREST_THRESHOLD else 4
            else:
                if elevation_value < MOUNTAIN_MIDDLE_LEVEL: base_biome_id = 5
                elif elevation_value < MOUNTAIN_UPPER_LEVEL: base_biome_id = 6
                elif elevation_value < MOUNTAIN_PEAK_LEVEL: base_biome_id = 7
                else: base_biome_id = 8

            # Terapkan detail di dalam setiap petak 6x6
            for x_offset in range(CHUNK_SIZE):
                for y_offset in range(CHUNK_SIZE):
                    x = chunk_x + x_offset
                    y = chunk_y + y_offset
                    
                    # Noise sekunder untuk variasi warna di dalam petak
                    nx_detail = x / DETAIL_SCALE
                    ny_detail = y / DETAIL_SCALE
                    detail_value = noise.pnoise2(nx_detail, ny_detail, octaves=4, base=SEED + 2) # Seed berbeda untuk detail
                    
                    # Tentukan variasi warna berdasarkan nilai noise detail
                    palette = BIOME_PALETTES[base_biome_id]
                    num_variations = len(palette)
                    
                    # Petakan nilai noise (-1 s/d 1) ke indeks palet (0 s/d num_variations-1)
                    color_variation_id = int(((detail_value + 1) / 2) * num_variations)
                    color_variation_id = max(0, min(num_variations - 1, color_variation_id))
                    
                    world_data[x, y] = (base_biome_id, color_variation_id)
                    
    return world_data