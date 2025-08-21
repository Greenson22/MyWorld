# src/sprite_editor/file_handler.py

import os
import json
from ..config.loader import ANIMAL_SPECIES

def load_sprite(state, history_handler):
    """Memuat sprite hewan saat ini dan mereset histori."""
    animal_name = state.animal_list[state.current_animal_index]
    sprite_key = state.sprite_keys[state.current_sprite_type_index]

    animal_data = ANIMAL_SPECIES.get(animal_name, {})
    sprites_list = animal_data.get("sprites", [])

    if state.current_sprite_type_index < len(sprites_list):
        state.grid_data = sprites_list[state.current_sprite_type_index]

    palettes = animal_data.get("palettes", [])
    if palettes:
        # Konversi warna ke format RGBA jika belum
        loaded_colors = palettes[0].get("colors", [])
        rgba_palette = []
        for color in loaded_colors:
            if len(color) == 3: # Jika hanya RGB, tambahkan Alpha
                rgba_palette.append(color + [255])
            else:
                rgba_palette.append(list(color))
        state.current_palette = rgba_palette

    state.selection_start = None
    state.selection_end = None
    history_handler.reset(state.grid_data)
    print(f"Loaded sprite: {animal_name} - {sprite_key}")

def save_sprite(state):
    """Menyimpan data sprite dan palet saat ini ke file JSON sprite."""
    animal_name = state.animal_list[state.current_animal_index]
    sprite_key = state.sprite_keys[state.current_sprite_type_index]

    filepath = os.path.join("src/animal_configs", f"{animal_name.lower()}_sprite.json")

    try:
        data = {}
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                data = json.load(f)

        if "sprites" not in data or not isinstance(data.get("sprites"), dict):
            data["sprites"] = {}
        if "palettes" not in data or not data.get("palettes"):
            data["palettes"] = [{"colors": [], "outline_color": [0, 0, 0]}]

        data["sprites"][sprite_key] = state.grid_data
        # Simpan sebagai list, bukan tuple, untuk konsistensi JSON
        data["palettes"][0]["colors"] = [list(c) for c in state.current_palette]


        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"Berhasil menyimpan data untuk {animal_name} ({sprite_key}) ke {filepath}")
    except Exception as e:
        print(f"Gagal menyimpan file: {e}")