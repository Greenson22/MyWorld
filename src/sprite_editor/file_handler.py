# src/sprite_editor/file_handler.py

import os
import json
from ..config.loader import ANIMAL_SPECIES

def load_sprite(state, history_handler):
    """Memuat sprite hewan saat ini dan mereset histori."""
    animal_name = state.animal_list[state.current_animal_index]
    sprite_key = state.sprite_keys[state.current_sprite_type_index]
    
    # Ambil data dari ANIMAL_SPECIES yang sudah dimuat
    animal_data = ANIMAL_SPECIES.get(animal_name, {})
    # Pastikan 'sprites' adalah list, bukan dict
    sprites_list = animal_data.get("sprites", [])
    
    if state.current_sprite_type_index < len(sprites_list):
        state.grid_data = sprites_list[state.current_sprite_type_index]
    
    palettes = animal_data.get("palettes", [])
    if palettes:
        state.current_palette = [list(c) for c in palettes[0].get("colors", [])]

    # Reset state seleksi dan histori
    state.selection_start = None
    state.selection_end = None
    history_handler.reset(state.grid_data)
    print(f"Loaded sprite: {animal_name} - {sprite_key}")

def save_sprite(state):
    """Menyimpan data sprite dan palet saat ini ke file JSON."""
    animal_name = state.animal_list[state.current_animal_index]
    sprite_key = state.sprite_keys[state.current_sprite_type_index]
    
    filepath = os.path.join("src/animal_configs", f"{animal_name.lower()}.json")

    try:
        # Baca data JSON yang ada
        with open(filepath, 'r') as f:
            data = json.load(f)

        # 'sprites' dalam file JSON adalah dictionary, bukan list
        if isinstance(data.get("sprites"), dict):
            data["sprites"][sprite_key] = state.grid_data
        
        # Simpan palet
        if data.get("palettes"):
            data["palettes"][0]["colors"] = state.current_palette

        # Tulis kembali ke file
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
            
        print(f"Berhasil menyimpan data untuk {animal_name} ({sprite_key}) ke {filepath}")
    except Exception as e:
        print(f"Gagal menyimpan file: {e}")