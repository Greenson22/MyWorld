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
# Definisikan bentuk hewan menggunakan grid.
# 0 = Kosong, 1 = Warna Primer, 2 = Warna Sekunder
DEER_SPRITE = [
    [0, 1, 0, 1, 0],
    [0, 1, 2, 1, 0],
    [0, 0, 1, 1, 1],
    [0, 0, 1, 0, 1],
    [0, 0, 2, 0, 2]
]

WOLF_SPRITE = [
    [0, 2, 2, 0, 0],
    [1, 1, 2, 1, 0],
    [0, 1, 1, 1, 1],
    [0, 1, 0, 1, 0],
    [0, 2, 0, 2, 0]
]

# --- KONFIGURASI HEWAN ---
# Menambahkan beberapa warna dan warna outline
ANIMAL_SPECIES = {
    "DEER": {
        "colors": [(139, 69, 19), (160, 82, 45)], # [Warna Primer, Warna Sekunder]
        "outline_color": (0, 0, 0),              # Hitam untuk outline
        "sprite": DEER_SPRITE
    },
    "WOLF": {
        "colors": [(128, 128, 128), (169, 169, 169)], # [Abu-abu tua, Abu-abu muda]
        "outline_color": (20, 20, 20),
        "sprite": WOLF_SPRITE
    },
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