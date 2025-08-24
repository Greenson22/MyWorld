# src/sprite_editor/file_handler.py

import os
import json
# PERBAIKAN: Hapus impor GRID_WIDTH dan GRID_HEIGHT
from ..config.loader import ANIMAL_SPECIES, BIOME_DATA

def load_data(state, history_handler):
    """Memuat data (sprite atau tile) saat ini dan mereset histori."""
    state.selection_start = None
    state.selection_end = None
    state.current_palette = []

    if state.is_editing_animal:
        animal_name = state.animal_list[state.current_index]
        sprite_key = state.sprite_keys[state.current_sprite_type_index]
        animal_data = ANIMAL_SPECIES.get(animal_name, {})
        
        sprites_list = animal_data.get("sprites", [])
        if state.current_sprite_type_index < len(sprites_list):
            state.grid_data = sprites_list[state.current_sprite_type_index]

        palettes = animal_data.get("palettes", [])
        if palettes:
            loaded_colors = palettes[0].get("colors", [])
            rgba_palette = [list(c) if len(c) == 4 else c + [255] for c in loaded_colors]
            state.current_palette = rgba_palette
        print(f"Loaded sprite: {animal_name} - {sprite_key}")
    else: # Mode Dunia
        biome_id = state.biome_list[state.current_index]
        biome_data = BIOME_DATA.get(biome_id, {})
        
        # PERBAIKAN: Buat grid kosong dengan ukuran yang benar
        default_grid = [[0] * state.grid_width for _ in range(state.grid_height)]
        
        state.grid_data = biome_data.get("preview_grid", default_grid)
        state.current_palette = biome_data.get("palette", [])
        print(f"Loaded biome: {biome_data.get('name', 'Unknown')}")
    
    history_handler.reset(state.grid_data)


def save_data(state):
    """Menyimpan data (sprite atau tile) saat ini."""
    if state.is_editing_animal:
        animal_name = state.animal_list[state.current_index]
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
            data["palettes"][0]["colors"] = [list(c) for c in state.current_palette]

            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)

            print(f"Berhasil menyimpan data untuk {animal_name} ({sprite_key}) ke {filepath}")
        except Exception as e:
            print(f"Gagal menyimpan file: {e}")
            
    else: # Mode Dunia
        biome_id = state.biome_list[state.current_index]
        filepath = "src/config/world_tiles.json"
        
        try:
            if BIOME_DATA.get(biome_id):
                BIOME_DATA[biome_id]["palette"] = [list(c) for c in state.current_palette]
                BIOME_DATA[biome_id]["preview_grid"] = state.grid_data
            
            with open(filepath, 'w') as f:
                json.dump(BIOME_DATA, f, indent=2)

            print(f"Berhasil menyimpan palet dan pratinjau untuk bioma ID {biome_id} ke {filepath}")
        except Exception as e:
            print(f"Gagal menyimpan file: {e}")