# src/animal.py

import random
from config import WORLD_WIDTH, WORLD_HEIGHT

class Animal:
    def __init__(self, x, y, species, symbol):
        self.x = x
        self.y = y
        self.species = species
        self.symbol = symbol

    def move(self, world_data):
        """
        Menggerakkan hewan secara acak ke tile yang bersebelahan.
        Hewan hanya bisa bergerak ke daratan (bukan air).
        """
        # Kemungkinan 50% hewan akan diam di setiap frame
        if random.random() < 0.98:
            return

        move_x = random.randint(-1, 1)
        move_y = random.randint(-1, 1)

        new_x = self.x + move_x
        new_y = self.y + move_y

        # Pastikan hewan tetap di dalam batas dunia
        if 0 <= new_x < WORLD_WIDTH and 0 <= new_y < WORLD_HEIGHT:
            # Hewan hanya bisa pindah ke tile darat (GRASSLAND atau FOREST)
            biome_type = world_data[new_x][new_y]
            if biome_type in [3, 4]: # 3: FOREST, 4: GRASSLAND
                self.x = new_x
                self.y = new_y