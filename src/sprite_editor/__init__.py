# src/sprite_editor/__init__.py

import pygame
import json
import os
import sys

from ..config.loader import ANIMAL_SPECIES
from .config import *
from .color_picker import ColorPicker
from .ui import draw_grid, draw_ui_panel, get_palette_rect, draw_selection_rect  # Impor baru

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

        # --- ATRIBUT BARU UNTUK SELEKSI, COPY, PASTE ---
        self.selection_start = None
        self.selection_end = None
        self.clipboard = None
        self.is_selecting = False
        # --- AKHIR ATRIBUT BARU ---

        self.load_current_animal_sprite()

    def load_current_animal_sprite(self):
        animal_name = self.animal_list[self.current_animal_index]
        self.grid_data = ANIMAL_SPECIES[animal_name]["sprites"][self.current_sprite_type_index]
        self.current_palette = [list(c) for c in ANIMAL_SPECIES[animal_name]["palettes"][0]["colors"]]
        self.selection_start = None # Reset seleksi saat ganti sprite
        self.selection_end = None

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
        keys = pygame.key.get_pressed()
        ctrl_pressed = keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]

        if event.type == pygame.KEYDOWN:
            # Navigasi sprite (tidak berubah)
            if not ctrl_pressed:
                nav_keys = {pygame.K_LEFT: -1, pygame.K_RIGHT: 1}
                if event.key in nav_keys:
                    self.current_animal_index = (self.current_animal_index + nav_keys[event.key]) % len(self.animal_list)
                    self.load_current_animal_sprite()
                
                nav_keys_ud = {pygame.K_UP: -1, pygame.K_DOWN: 1}
                if event.key in nav_keys_ud:
                    self.current_sprite_type_index = (self.current_sprite_type_index + nav_keys_ud[event.key]) % len(self.sprite_keys)
                    self.load_current_animal_sprite()

            if event.key == pygame.K_s and not ctrl_pressed: self.save_current_animal_sprite()
            if event.key == pygame.K_ESCAPE: 
                self.selection_start = None
                self.selection_end = None

            # --- LOGIKA COPY & PASTE ---
            if ctrl_pressed and event.key == pygame.K_c: self.copy_selection()
            if ctrl_pressed and event.key == pygame.K_v: self.paste_selection()
            # --- AKHIR LOGIKA COPY & PASTE ---

        # --- LOGIKA MENGGAMBAR & SELEKSI ---
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            grid_x, grid_y = x // CELL_SIZE, y // CELL_SIZE

            if event.button == 1: # Tombol Kiri
                if ctrl_pressed: # Mulai seleksi
                    self.is_selecting = True
                    self.selection_start = (grid_x, grid_y)
                    self.selection_end = (grid_x, grid_y)
                else: # Menggambar
                    if x < GRID_WIDTH * CELL_SIZE and y < GRID_HEIGHT * CELL_SIZE:
                        self.grid_data[grid_y][grid_x] = self.selected_color_index
            elif event.button == 3: # Tombol Kanan (Menghapus)
                if x < GRID_WIDTH * CELL_SIZE and y < GRID_HEIGHT * CELL_SIZE:
                    self.grid_data[grid_y][grid_x] = 0

            # Logika color picker (tidak berubah)
            for i, _ in enumerate(self.current_palette):
                if get_palette_rect(i).collidepoint(event.pos) and event.button == 1:
                    self.selected_color_index = i + 1
                    current_time = pygame.time.get_ticks()
                    if current_time - self.last_click_time < 300:
                        self.editing_color_index = i
                        picker_pos = get_palette_rect(i).topright
                        self.color_picker = ColorPicker(picker_pos[0] + 5, picker_pos[1], self.current_palette[i])
                    self.last_click_time = current_time

        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1: self.is_selecting = False

        if event.type == pygame.MOUSEMOTION:
            if self.is_selecting: # Memperbarui area seleksi
                x, y = event.pos
                self.selection_end = (x // CELL_SIZE, y // CELL_SIZE)
            # Logika menggambar dengan drag (tidak berubah)
            elif event.buttons[0] or event.buttons[2]:
                if not ctrl_pressed:
                    x, y = event.pos
                    if x < GRID_WIDTH * CELL_SIZE and y < GRID_HEIGHT * CELL_SIZE:
                        grid_x, grid_y = x // CELL_SIZE, y // CELL_SIZE
                        if event.buttons[0]: self.grid_data[grid_y][grid_x] = self.selected_color_index
                        elif event.buttons[2]: self.grid_data[grid_y][grid_x] = 0
    
    def copy_selection(self):
        if not self.selection_start or not self.selection_end: return
        x1 = min(self.selection_start[0], self.selection_end[0])
        y1 = min(self.selection_start[1], self.selection_end[1])
        x2 = max(self.selection_start[0], self.selection_end[0])
        y2 = max(self.selection_start[1], self.selection_end[1])

        self.clipboard = []
        for y in range(y1, y2 + 1):
            row = []
            for x in range(x1, x2 + 1):
                if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
                    row.append(self.grid_data[y][x])
            self.clipboard.append(row)
        print("Piksel disalin ke clipboard!")

    def paste_selection(self):
        if not self.clipboard: return
        mouse_x, mouse_y = pygame.mouse.get_pos()
        start_x, start_y = mouse_x // CELL_SIZE, mouse_y // CELL_SIZE
        
        for r, row_data in enumerate(self.clipboard):
            for c, cell_value in enumerate(row_data):
                paste_x, paste_y = start_x + c, start_y + r
                if 0 <= paste_x < GRID_WIDTH and 0 <= paste_y < GRID_HEIGHT:
                    self.grid_data[paste_y][paste_x] = cell_value
        print("Piksel ditempel dari clipboard!")

    def draw(self):
        self.screen.fill(BLACK)
        draw_grid(self.screen, self.grid_data, self.current_palette)
        # --- GAMBAR AREA SELEKSI ---
        if self.selection_start and self.selection_end:
            draw_selection_rect(self.screen, self.selection_start, self.selection_end)
        # --- AKHIR GAMBAR AREA SELEKSI ---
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