# config.py (Versi Diperbarui)

import numpy as np

# --- Konfigurasi dan Konstanta ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600

# Ukuran dunia dalam tile (tetap)
WORLD_WIDTH = 400
WORLD_HEIGHT = 300

# Kecepatan gerak kamera
CAMERA_SPEED = 1

# Warna untuk setiap bioma
OCEAN = (46, 80, 112)
WATER = (64, 164, 223)
GRASSLAND = (87, 156, 43)
FOREST = (34, 87, 20)
BEACH = (237, 201, 175)

BIOME_COLORS = {
    0: OCEAN, 1: WATER, 2: BEACH, 3: FOREST, 4: GRASSLAND
}

# Threshold untuk menentukan tipe tile
WATER_LEVEL = -0.1
BEACH_LEVEL = -0.05
FOREST_THRESHOLD = 0.3

# Pengaturan Noise
SCALE = 100.0
OCTAVES = 6
PERSISTENCE = 0.5
LACUNARITY = 2.0
SEED = np.random.randint(0, 100)