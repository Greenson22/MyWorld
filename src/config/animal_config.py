# src/config/animal_config.py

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
    [1, 0, 1, 0, 1],  # Kaki belakang terangkat
    [0, 0, 2, 0, 0]   # Kaki depan sedikit maju
]

# --- KONFIGURASI HEWAN ---
ANIMAL_SPECIES = {
    "DEER": {
        "colors": [(139, 69, 19), (160, 82, 45)],
        "outline_color": (0, 0, 0),
        "sprites": [DEER_SPRITE_IDLE, DEER_SPRITE_WALK],
        "speed": 0.05,  # Kecepatan gerak Rusa
        "wander_chance": 0.01, # Peluang untuk bergerak acak
        "health": 100,
        "diet": "herbivore"
    },
    "WOLF": {
        "colors": [(128, 128, 128), (169, 169, 169)],
        "outline_color": (20, 20, 20),
        "sprites": [WOLF_SPRITE_IDLE, WOLF_SPRITE_WALK],
        "speed": 0.04,  # Kecepatan gerak Serigala
        "wander_chance": 0.02, # Peluang untuk bergerak acak
        "health": 150,
        "diet": "carnivore"
    },
}