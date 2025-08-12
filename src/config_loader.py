import os
import json

def load_animal_configs(directory="src/animal_configs"):
    """
    Memuat semua file konfigurasi hewan (.json) dari direktori yang diberikan.
    Nama file (tanpa ekstensi) akan digunakan sebagai kunci spesies (dalam huruf besar).
    """
    configs = {}
    if not os.path.exists(directory):
        print(f"Peringatan: Direktori konfigurasi tidak ditemukan di '{directory}'")
        return configs

    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            filepath = os.path.join(directory, filename)
            species_name = os.path.splitext(filename)[0].upper()
            try:
                with open(filepath, 'r') as f:
                    config_data = json.load(f)
                    # Mengubah daftar sprite menjadi format yang diharapkan (daftar dari nilai-nilai dict)
                    if 'sprites' in config_data and isinstance(config_data['sprites'], dict):
                        config_data['sprites'] = list(config_data['sprites'].values())
                    configs[species_name] = config_data
            except json.JSONDecodeError:
                print(f"Error: Gagal memuat file JSON '{filename}'. Format tidak valid.")
            except Exception as e:
                print(f"Error saat memproses {filename}: {e}")
                
    return configs

# Muat konfigurasi saat modul ini diimpor
ANIMAL_SPECIES = load_animal_configs()