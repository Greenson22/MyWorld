# config.py

import numpy as np

# --- Konfigurasi dan Konstanta ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
TILE_SIZE = 5  # Ubah untuk memperbesar/memperkecil tile

# Pastikan ukuran layar bisa dibagi habis oleh TILE_SIZE
WORLD_WIDTH = SCREEN_WIDTH // TILE_SIZE
WORLD_HEIGHT = SCREEN_HEIGHT // TILE_SIZE

# Warna untuk setiap bioma
#            R    G    B
OCEAN = (46, 80, 112)
WATER = (64, 164, 223)
GRASSLAND = (87, 156, 43)
FOREST = (34, 87, 20)
BEACH = (237, 201, 175)

# Buat dictionary untuk mapping data ke warna
BIOME_COLORS = {
    0: OCEAN,
    1: WATER,
    2: BEACH,
    3: FOREST,
    4: GRASSLAND
}

# Threshold untuk menentukan tipe tile berdasarkan nilai noise
WATER_LEVEL = -0.1
BEACH_LEVEL = -0.05
FOREST_THRESHOLD = 0.3

# Pengaturan Noise
SCALE = 100.0
OCTAVES = 6
PERSISTENCE = 0.5
LACUNARITY = 2.0
SEED = np.random.randint(0, 100)