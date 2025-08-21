# src/config/loader.py

import os
import json

# BARIS YANG BERMASALAH TELAH DIHAPUS

def load_animal_configs(directory="src/animal_configs"):
    """
    Memuat dan menggabungkan konfigurasi sprite dan perilaku hewan dari 
    file-file dengan akhiran _behavior.json dan _sprite.json.
    """
    configs = {}
    if not os.path.exists(directory):
        print(f"Peringatan: Direktori konfigurasi tidak ditemukan di '{directory}'")
        return configs

    # 1. Muat semua data perilaku terlebih dahulu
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
                except json.JSONDecodeError:
                    print(f"Error: Gagal memuat file JSON sprite '{filename}'. Format tidak valid.")
                except Exception as e:
                    print(f"Error saat memproses sprite {filename}: {e}")
            else:
                print(f"Peringatan: Ditemukan file sprite '{filename}' tetapi tidak ada file behavior yang cocok.")

    return configs

# Muat konfigurasi saat modul ini diimpor
ANIMAL_SPECIES = load_animal_configs()