# config.py (Versi Diperbarui)

import numpy as np

# --- Konfigurasi dan Konstanta ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
WORLD_WIDTH = 400
WORLD_HEIGHT = 300
CAMERA_SPEED = 1

# --- Warna Bioma ---
OCEAN = (46, 80, 112)
WATER = (64, 164, 223)
GRASSLAND = (87, 156, 43)
FOREST = (34, 87, 20)
BEACH = (237, 201, 175)
BIOME_COLORS = {0: OCEAN, 1: WATER, 2: BEACH, 3: FOREST, 4: GRASSLAND}

# --- BENTUK PIXEL ART HEWAN ---
# Definisikan bentuk hewan menggunakan grid (1 = ada, 0 = kosong)
DEER_SPRITE = [
    [0, 1, 0, 1, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 1, 1, 1],
    [0, 0, 1, 0, 1],
    [0, 0, 1, 0, 1]
]

WOLF_SPRITE = [
    [0, 1, 1, 0, 0],
    [1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1],
    [0, 1, 0, 1, 0],
    [0, 1, 0, 1, 0]
]

# --- KONFIGURASI HEWAN ---
# Menggunakan "sprite" yang sudah didefinisikan
ANIMAL_SPECIES = {
    "DEER": {"color": (139, 69, 19), "sprite": DEER_SPRITE},   # Coklat
    "WOLF": {"color": (128, 128, 128), "sprite": WOLF_SPRITE}, # Abu-abu
}

# --- Pengaturan Noise ---
WATER_LEVEL = -0.1
BEACH_LEVEL = -0.05
FOREST_THRESHOLD = 0.3
SCALE = 100.0
OCTAVES = 6
PERSISTENCE = 0.5
LACUNARITY = 2.0
SEED = np.random.randint(0, 100)