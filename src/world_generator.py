# world_generator.py (Versi Diperbarui)

import noise
import numpy as np
import random
from config import *
from animal import Animal

def generate_world():
    """Menghasilkan data dunia menggunakan Perlin Noise."""
    world_data = np.zeros((WORLD_WIDTH, WORLD_HEIGHT))

    for x in range(WORLD_WIDTH):
        for y in range(WORLD_HEIGHT):
            nx = x / SCALE
            ny = y / SCALE
            
            elevation_value = noise.pnoise2(nx, ny, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED)
            biome_value = noise.pnoise2(nx + 10, ny + 10, octaves=OCTAVES, persistence=PERSISTENCE, lacunarity=LACUNARITY, base=SEED + 1)

            if elevation_value < WATER_LEVEL:
                if elevation_value < WATER_LEVEL - 0.4:
                    world_data[x][y] = 0
                else:
                    world_data[x][y] = 1
            elif elevation_value < BEACH_LEVEL:
                world_data[x][y] = 2
            else:
                if biome_value > FOREST_THRESHOLD:
                    world_data[x][y] = 3
                else:
                    world_data[x][y] = 4
    
    return world_data

def spawn_animal_at(world_data, animals_list, species, x, y):
    """
    Memunculkan satu hewan di koordinat tertentu jika valid.
    Mengembalikan pesan status.
    """
    if not (0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT):
        return f"Error: Koordinat ({x},{y}) di luar batas dunia."

    if world_data[x][y] not in [3, 4]: 
        return f"Error: Tidak bisa spawn di air. Koordinat ({x},{y}) bukan daratan."

    animal = Animal(x, y, species)
    animals_list.append(animal)
    
    return f"Berhasil spawn {species} di ({x},{y})."

# --- FUNGSI BARU ---
def find_random_spawnable_location(world_data, max_attempts=100):
    """
    Mencari koordinat daratan (bukan air) secara acak.
    Mengembalikan (x, y) jika berhasil, atau None jika gagal.
    """
    for _ in range(max_attempts):
        x = random.randint(0, WORLD_WIDTH - 1)
        y = random.randint(0, WORLD_HEIGHT - 1)
        if world_data[x][y] in [3, 4]: # 3: Forest, 4: Grassland
            return x, y
    return None # Gagal menemukan lokasi setelah beberapa kali percobaan