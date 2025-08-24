# src/sprite_editor/state.py

import pygame
# DIUBAH: Impor BIOME_DATA dari config
from ..config.loader import ANIMAL_SPECIES, BIOME_DATA
from .config import GRID_WIDTH, GRID_HEIGHT

class EditorState:
    """Menenkapsulasi semua variabel state untuk Sprite Editor."""
    def __init__(self):
        # Tambahkan state untuk beralih antara mengedit hewan dan dunia
        self.is_editing_animal = True

        self.animal_list = list(ANIMAL_SPECIES.keys())
        # DIUBAH: Gunakan BIOME_DATA untuk mendapatkan daftar bioma
        self.biome_list = list(BIOME_DATA.keys())

        # Gunakan satu indeks umum untuk hewan atau bioma
        self.current_index = 0
        self.sprite_keys = ["idle", "walk"]
        self.current_sprite_type_index = 0

        self.grid_data = [[0] * GRID_WIDTH for _ in range(GRID_HEIGHT)]
        self.current_palette = [] # Akan berisi list warna [R, G, B, A]
        self.selected_color_index = 1
        self.last_click_time = 0

        self.color_picker = None
        self.editing_color_index = -1

        self.background_color = (50, 50, 50)
        self.is_editing_background = False

        # State untuk seleksi dan clipboard
        self.selection_start = None
        self.selection_end = None
        self.clipboard = None
        self.is_selecting = False