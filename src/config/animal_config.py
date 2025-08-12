# src/config/animal_config.py

import random

# --- BENTUK PIXEL ART HEWAN (DENGAN FRAME ANIMASI) ---
# (Definisi sprite tidak berubah)
DEER_SPRITE_IDLE = [
    [0, 1, 0, 1, 0], [0, 1, 2, 1, 0], [0, 0, 1, 1, 1], [0, 0, 1, 0, 1], [0, 0, 2, 0, 2]
]
DEER_SPRITE_WALK = [
    [0, 1, 0, 1, 0], [0, 1, 2, 1, 0], [0, 0, 1, 1, 1], [0, 1, 0, 1, 0], [2, 0, 2, 0, 0]
]
WOLF_SPRITE_IDLE = [
    [0, 2, 2, 0, 0], [1, 1, 2, 1, 0], [0, 1, 1, 1, 1], [0, 1, 0, 1, 0], [0, 2, 0, 2, 0]
]
WOLF_SPRITE_WALK = [
    [0, 2, 2, 0, 0], [1, 1, 2, 1, 0], [0, 1, 1, 1, 1], [1, 0, 1, 0, 1], [0, 0, 2, 0, 0]
]

# --- KONFIGURASI HEWAN ---
ANIMAL_SPECIES = {
    "DEER": {
        "palettes": [
            { "colors": [(139, 69, 19), (160, 82, 45)], "outline_color": (0, 0, 0) },
            { "colors": [(210, 180, 140), (205, 133, 63)], "outline_color": (54, 30, 8) },
            { "colors": [(101, 67, 33), (85, 51, 17)], "outline_color": (0, 0, 0) }
        ],
        "sprites": [DEER_SPRITE_IDLE, DEER_SPRITE_WALK],
        "speed": 0.06,
        "wander_chance": 0.01,
        "health": 50,
        "diet": "herbivore",
        "detection_radius": 8,
        "predators": ["WOLF"],
        "prey": [],
        # --- BARU: Atribut Stamina ---
        "max_stamina": 100,
        "stamina_recovery_rate": 0.5
    },
    "WOLF": {
        "palettes": [
            { "colors": [(192, 192, 192), (105, 105, 105)], "outline_color": (0, 0, 0) },
            { "colors": [(50, 50, 50), (80, 80, 80)], "outline_color": (0, 0, 0) },
            { "colors": [(245, 245, 245), (220, 220, 220)], "outline_color": (50, 50, 50) }
        ],
        "sprites": [WOLF_SPRITE_IDLE, WOLF_SPRITE_WALK],
        "speed": 0.045,
        "wander_chance": 0.02,
        "health": 150,
        "diet": "carnivore",
        "detection_radius": 10,
        "attack_power": 10,
        "attack_cooldown": 60,
        "predators": [],
        "prey": ["DEER"],
        # --- BARU: Atribut Stamina ---
        "max_stamina": 120,
        "stamina_recovery_rate": 0.3
    },
}