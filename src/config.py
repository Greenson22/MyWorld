# config.py (Versi Diperbarui dengan Bioma Gunung)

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
# BARU: Warna untuk lapisan gunung
MOUNTAIN_LOWER = (139, 137, 137)
MOUNTAIN_MIDDLE = (169, 169, 169)
MOUNTAIN_UPPER = (211, 211, 211)
MOUNTAIN_PEAK = (255, 250, 250)

BIOME_COLORS = {
    0: OCEAN, 1: WATER, 2: BEACH, 3: FOREST, 4: GRASSLAND,
    # BARU: Tambahkan bioma gunung ke kamus
    5: MOUNTAIN_LOWER, 6: MOUNTAIN_MIDDLE, 7: MOUNTAIN_UPPER, 8: MOUNTAIN_PEAK
}


# --- BENTUK PIXEL ART HEWAN (DENGAN FRAME ANIMASI) ---
# Frame 1: Berdiri
DEER_SPRITE_IDLE = [
    [0, 1, 0, 1, 0],
    [0, 1, 2, 1, 0],
    [0, 0, 1, 1, 1],
    [0, 0, 1, 0, 1],
    [0, 0, 2, 0, 2]
]
# Frame 2: Melangkah
DEER_SPRITE_WALK = [
    [0, 1, 0, 1, 0],
    [0, 1, 2, 1, 0],
    [0, 0, 1, 1, 1],
    [0, 1, 0, 1, 0], 
    [2, 0, 2, 0, 0]
]

# Frame 1: Berdiri
WOLF_SPRITE_IDLE = [
    [0, 2, 2, 0, 0],
    [1, 1, 2, 1, 0],
    [0, 1, 1, 1, 1],
    [0, 1, 0, 1, 0],
    [0, 2, 0, 2, 0]
]
# Frame 2: Melangkah
WOLF_SPRITE_WALK = [
    [0, 2, 2, 0, 0],
    [1, 1, 2, 1, 0],
    [0, 1, 1, 1, 1],
    [1, 0, 1, 0, 0], 
    [0, 2, 0, 2, 0]
]


# --- KONFIGURASI HEWAN ---
ANIMAL_SPECIES = {
    "DEER": {
        "colors": [(139, 69, 19), (160, 82, 45)],
        "outline_color": (0, 0, 0),
        "sprites": [DEER_SPRITE_IDLE, DEER_SPRITE_WALK]
    },
    "WOLF": {
        "colors": [(128, 128, 128), (169, 169, 169)],
        "outline_color": (20, 20, 20),
        "sprites": [WOLF_SPRITE_IDLE, WOLF_SPRITE_WALK]
    },
}

# --- Pengaturan Noise ---
WATER_LEVEL = -0.1
BEACH_LEVEL = -0.05
FOREST_THRESHOLD = 0.3
# BARU: Level ketinggian untuk gunung
MOUNTAIN_LEVEL = 0.4
MOUNTAIN_MIDDLE_LEVEL = 0.55
MOUNTAIN_UPPER_LEVEL = 0.65
MOUNTAIN_PEAK_LEVEL = 0.75

SCALE = 100.0
OCTAVES = 6
PERSISTENCE = 0.5
LACUNARITY = 2.0
SEED = np.random.randint(0, 100)