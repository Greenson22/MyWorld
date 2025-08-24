# src/config/loader.py

import os
import json

def load_world_configs(filepath="src/config/world_tiles.json"):
    """
    Memuat konfigurasi bioma dunia dari satu file JSON.
    Kunci JSON harus berupa string ID bioma.
    """
    if not os.path.exists(filepath):
        print(f"Peringatan: File konfigurasi dunia tidak ditemukan di '{filepath}'")
        return {}
    
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            # Konversi kunci string dari JSON ke integer
            return {int(k): v for k, v in data.items()}
    except Exception as e:
        print(f"Error saat memproses file {filepath}: {e}")
        return {}

def load_animal_configs(directory="src/animal_configs"):
    """
    Memuat dan menggabungkan konfigurasi sprite dan perilaku hewan.
    """
    configs = {}
    if not os.path.exists(directory):
        print(f"Peringatan: Direktori konfigurasi tidak ditemukan di '{directory}'")
        return configs

    # 1. Muat data perilaku
    for filename in os.listdir(directory):
        if filename.endswith("_behavior.json"):
            filepath = os.path.join(directory, filename)
            species_name = filename.replace("_behavior.json", "").upper()
            try:
                with open(filepath, 'r') as f:
                    configs[species_name] = json.load(f)
            except Exception as e:
                print(f"Error saat memproses behavior {filename}: {e}")

    # 2. Muat data sprite dan gabungkan
    for filename in os.listdir(directory):
        if filename.endswith("_sprite.json"):
            filepath = os.path.join(directory, filename)
            species_name = filename.replace("_sprite.json", "").upper()
            if species_name in configs:
                try:
                    with open(filepath, 'r') as f:
                        sprite_data = json.load(f)
                        if 'sprites' in sprite_data and isinstance(sprite_data['sprites'], dict):
                            sprite_data['sprites'] = list(sprite_data['sprites'].values())
                        configs[species_name].update(sprite_data)
                except Exception as e:
                    print(f"Error saat memproses sprite {filename}: {e}")
            else:
                print(f"Peringatan: Ditemukan file sprite '{filename}' tetapi tidak ada file behavior yang cocok.")

    return configs

# Muat semua konfigurasi saat modul diimpor
ANIMAL_SPECIES = load_animal_configs()
BIOME_DATA = load_world_configs()