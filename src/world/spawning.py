# src/world/spawning.py

import random
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT
from animal import Animal

def spawn_animal_at(world_data, animals_list, species, x, y):
    """
    Memunculkan satu hewan di koordinat tertentu jika valid.
    Hewan bisa muncul di daratan rendah dan kaki gunung.
    """
    if not (0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT):
        return f"Error: Koordinat ({x},{y}) di luar batas dunia."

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
        if world_data[x][y] in spawnable_biomes: 
            return x, y
    return None