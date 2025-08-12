# world_generator.py (Versi Diperbarui dengan Gunung)

import noise
import numpy as np
import random
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT
from config.world_config import *
from config.animal_config import ANIMAL_SPECIES
from animal import Animal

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
            # DIUBAH: Logika untuk daratan biasa dan gunung
            elif elevation_value < MOUNTAIN_LEVEL:
                # Ini adalah daratan rendah (padang rumput atau hutan)
                if biome_value > FOREST_THRESHOLD:
                    world_data[x][y] = 3 # FOREST
                else:
                    world_data[x][y] = 4 # GRASSLAND
            else:
                # Ini adalah area pegunungan, buat bioma bertingkat
                if elevation_value < MOUNTAIN_MIDDLE_LEVEL:
                    world_data[x][y] = 5 # MOUNTAIN_LOWER
                elif elevation_value < MOUNTAIN_UPPER_LEVEL:
                    world_data[x][y] = 6 # MOUNTAIN_MIDDLE
                elif elevation_value < MOUNTAIN_PEAK_LEVEL:
                    world_data[x][y] = 7 # MOUNTAIN_UPPER
                else:
                    world_data[x][y] = 8 # MOUNTAIN_PEAK
    
    return world_data

def spawn_animal_at(world_data, animals_list, species, x, y):
    """
    Memunculkan satu hewan di koordinat tertentu jika valid.
    Hewan bisa muncul di daratan rendah dan kaki gunung.
    """
    if not (0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT):
        return f"Error: Koordinat ({x},{y}) di luar batas dunia."

    # DIUBAH: Izinkan spawn di kaki gunung (ID 5)
    spawnable_biomes = [3, 4, 5] # Forest, Grassland, Mountain_Lower
    if world_data[x][y] not in spawnable_biomes: 
        return f"Error: Tidak bisa spawn di lokasi tersebut. Koordinat ({x},{y}) bukan daratan yang sesuai."

    animal = Animal(x, y, species)
    animals_list.append(animal)
    
    return f"Berhasil spawn {species} di ({x},{y})."

def find_random_spawnable_location(world_data, max_attempts=100):
    """
    Mencari koordinat yang bisa dihuni (bukan air atau puncak gunung) secara acak.
    """
    spawnable_biomes = [3, 4, 5] # Forest, Grassland, Mountain_Lower
    for _ in range(max_attempts):
        x = random.randint(0, WORLD_WIDTH - 1)
        y = random.randint(0, WORLD_HEIGHT - 1)
        # DIUBAH: Periksa bioma yang bisa dihuni
        if world_data[x][y] in spawnable_biomes: 
            return x, y
    return None