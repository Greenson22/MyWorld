# src/sprite_editor/__init__.py

import pygame
import json
import os
import sys

from ..config.loader import ANIMAL_SPECIES
from .config import *
from .color_picker import ColorPicker
from .ui import draw_grid, draw_ui_panel, get_palette_rect

class SpriteEditor:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Sprite Editor Hewan")
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.clock = pygame.time.Clock()

        self.animal_list = list(ANIMAL_SPECIES.keys())
        self.current_animal_index = 0
        self.sprite_keys = ["idle", "walk"]
        self.current_sprite_type_index = 0

        self.grid_data = [[0] * GRID_WIDTH for _ in range(GRID_HEIGHT)]
        self.current_palette = []
        self.selected_color_index = 1
        self.last_click_time = 0

        self.color_picker = None
        self.editing_color_index = -1

        self.load_current_animal_sprite()

    def load_current_animal_sprite(self):
        animal_name = self.animal_list[self.current_animal_index]
        self.grid_data = ANIMAL_SPECIES[animal_name]["sprites"][self.current_sprite_type_index]
        self.current_palette = [list(c) for c in ANIMAL_SPECIES[animal_name]["palettes"][0]["colors"]]

    def save_current_animal_sprite(self):
        animal_name = self.animal_list[self.current_animal_index]
        sprite_key = self.sprite_keys[self.current_sprite_type_index]
        filepath = os.path.join("src/animal_configs", f"{animal_name.lower()}.json")
        try:
            with open(filepath, 'r') as f: data = json.load(f)
            if isinstance(data.get("sprites"), dict): data["sprites"][sprite_key] = self.grid_data
            if data.get("palettes"): data["palettes"][0]["colors"] = self.current_palette
            with open(filepath, 'w') as f: json.dump(data, f, indent=2)
            print(f"Berhasil menyimpan data untuk {animal_name} ({sprite_key}) ke {filepath}")
        except Exception as e: print(f"Gagal menyimpan file: {e}")

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: return False

            if self.color_picker:
                if self.color_picker.handle_event(event):
                    self.current_palette[self.editing_color_index] = self.color_picker.color
                    self.color_picker = None
                    self.editing_color_index = -1
            else:
                self.handle_main_input(event)
        return True

    def handle_main_input(self, event):
        if event.type == pygame.KEYDOWN:
            keys = {pygame.K_LEFT: -1, pygame.K_RIGHT: 1}
            if event.key in keys:
                self.current_animal_index = (self.current_animal_index + keys[event.key]) % len(self.animal_list)
                self.load_current_animal_sprite()
            
            keys = {pygame.K_UP: -1, pygame.K_DOWN: 1}
            if event.key in keys:
                self.current_sprite_type_index = (self.current_sprite_type_index + keys[event.key]) % len(self.sprite_keys)
                self.load_current_animal_sprite()

            if event.key == pygame.K_s: self.save_current_animal_sprite()

       # Menggambar dengan klik kiri atau kanan
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if x < GRID_WIDTH * CELL_SIZE and y < GRID_HEIGHT * CELL_SIZE:
                grid_x, grid_y = x // CELL_SIZE, y // CELL_SIZE
                if event.button == 1: self.grid_data[grid_y][grid_x] = self.selected_color_index
                elif event.button == 3: self.grid_data[grid_y][grid_x] = 0
            
            for i, _ in enumerate(self.current_palette):
                if get_palette_rect(i).collidepoint(event.pos) and event.button == 1:
                    self.selected_color_index = i + 1
                    current_time = pygame.time.get_ticks()
                    if current_time - self.last_click_time < 300: # Deteksi double-click
                        self.editing_color_index = i
                        picker_pos = get_palette_rect(i).topright
                        self.color_picker = ColorPicker(picker_pos[0] + 5, picker_pos[1], self.current_palette[i])
                    self.last_click_time = current_time

        # Menggambar dengan menyeret mouse (drag)
        if event.type == pygame.MOUSEMOTION:
            # event.buttons[0] bernilai True jika tombol kiri mouse ditekan
            # event.buttons[2] bernilai True jika tombol kanan mouse ditekan
            if event.buttons[0] or event.buttons[2]:
                x, y = event.pos
                if x < GRID_WIDTH * CELL_SIZE and y < GRID_HEIGHT * CELL_SIZE:
                    grid_x, grid_y = x // CELL_SIZE, y // CELL_SIZE
                    if event.buttons[0]: # Menggambar dengan drag kiri
                        self.grid_data[grid_y][grid_x] = self.selected_color_index
                    elif event.buttons[2]: # Menghapus dengan drag kanan
                        self.grid_data[grid_y][grid_x] = 0

    def draw(self):
        self.screen.fill(BLACK)
        draw_grid(self.screen, self.grid_data, self.current_palette)
        draw_ui_panel(self.screen, self)
        if self.color_picker: self.color_picker.draw(self.screen)
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_input()
            self.draw()
            self.clock.tick(30)
        pygame.quit()

def run_editor():
    """Fungsi utama untuk membuat instance dan menjalankan editor."""
    editor = SpriteEditor()
    editor.run()