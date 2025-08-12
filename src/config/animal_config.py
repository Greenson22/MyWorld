# src/config/animal_config.py

import random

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
# Frame 2: Melangkah (Animasi Diperbarui)
WOLF_SPRITE_WALK = [
    [0, 2, 2, 0, 0],
    [1, 1, 2, 1, 0],
    [0, 1, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [0, 0, 2, 0, 0]
]

# --- KONFIGURASI HEWAN ---
ANIMAL_SPECIES = {
    "DEER": {
        "palettes": [
            { "colors": [(139, 69, 19), (160, 82, 45)], "outline_color": (0, 0, 0) }, # Coklat Klasik
            { "colors": [(210, 180, 140), (205, 133, 63)], "outline_color": (54, 30, 8) }, # Coklat Muda
            { "colors": [(101, 67, 33), (85, 51, 17)], "outline_color": (0, 0, 0) } # Coklat Tua
        ],
        "sprites": [DEER_SPRITE_IDLE, DEER_SPRITE_WALK],
        "speed": 0.05,
        "wander_chance": 0.01,
        "health": 100,
        "diet": "herbivore"
    },
    "WOLF": {
        "palettes": [
            { "colors": [(192, 192, 192), (105, 105, 105)], "outline_color": (0, 0, 0) }, # Abu-abu
            { "colors": [(50, 50, 50), (80, 80, 80)], "outline_color": (0, 0, 0) }, # Hitam
            { "colors": [(245, 245, 245), (220, 220, 220)], "outline_color": (50, 50, 50) } # Putih
        ],
        "sprites": [WOLF_SPRITE_IDLE, WOLF_SPRITE_WALK],
        "speed": 0.04,
        "wander_chance": 0.02,
        "health": 150,
        "diet": "carnivore"
    },
}