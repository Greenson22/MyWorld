# src/sprite_editor/state.py

import pygame
from ..config.loader import ANIMAL_SPECIES, BIOME_DATA
from .config import ANIMAL_GRID_WIDTH, ANIMAL_GRID_HEIGHT, TILE_GRID_WIDTH, TILE_GRID_HEIGHT

class EditorState:
    """Menenkapsulasi semua variabel state untuk Sprite Editor."""
    def __init__(self):
        self.is_editing_animal = True
        
        # Atribut untuk ukuran grid dinamis
        self.grid_width = ANIMAL_GRID_WIDTH
        self.grid_height = ANIMAL_GRID_HEIGHT

        self.animal_list = list(ANIMAL_SPECIES.keys())
        self.biome_list = list(BIOME_DATA.keys())

        self.current_index = 0
        self.sprite_keys = ["idle", "walk"]
        self.current_sprite_type_index = 0

        self.grid_data = [[0] * self.grid_width for _ in range(self.grid_height)]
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

    def switch_mode(self):
        """Beralih antara mode edit hewan dan tile, lalu perbarui ukuran grid."""
        self.is_editing_animal = not self.is_editing_animal
        if self.is_editing_animal:
            self.grid_width = ANIMAL_GRID_WIDTH
            self.grid_height = ANIMAL_GRID_HEIGHT
        else:
            self.grid_width = TILE_GRID_WIDTH
            self.grid_height = TILE_GRID_HEIGHT
        
        self.current_index = 0
        # Inisialisasi ulang grid_data dengan ukuran baru
        self.grid_data = [[0] * self.grid_width for _ in range(self.grid_height)]