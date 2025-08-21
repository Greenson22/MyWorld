# src/sprite_editor.py

import pygame
import json
import os
from config.loader import ANIMAL_SPECIES

# --- Konfigurasi ---
CELL_SIZE = 20
GRID_WIDTH, GRID_HEIGHT = 12, 12
SCREEN_WIDTH = GRID_WIDTH * CELL_SIZE + 250 # Perlebar UI
SCREEN_HEIGHT = GRID_HEIGHT * CELL_SIZE + 150
FONT_SIZE = 20

# --- Warna ---
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
LIGHT_GREY = (200, 200, 200)
GREY = (100, 100, 100)
DARK_GREY = (50, 50, 50)
YELLOW = (255, 255, 0)

# --- Kelas Baru: ColorPicker ---
class ColorPicker:
    def __init__(self, x, y, initial_color=(255, 0, 0)):
        self.rect = pygame.Rect(x, y, 200, 160)
        self.font = pygame.font.Font(None, 22)
        self.color = list(initial_color)
        self.sliders = []
        self.active_slider = None
        self.ok_button_rect = pygame.Rect(self.rect.x + 70, self.rect.y + 125, 60, 25)

        for i in range(3):
            slider_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 40 + i * 25, 150, 15)
            self.sliders.append(slider_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.ok_button_rect.collidepoint(event.pos):
                return True # Sinyal untuk menutup

            self.active_slider = None
            for i, slider_rect in enumerate(self.sliders):
                if slider_rect.collidepoint(event.pos):
                    self.active_slider = i
                    self.update_color(event.pos)
                    break
        
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.active_slider = None
        
        if event.type == pygame.MOUSEMOTION and self.active_slider is not None:
            self.update_color(event.pos)
        
        return False

    def update_color(self, mouse_pos):
        slider_rect = self.sliders[self.active_slider]
        # Hitung nilai warna berdasarkan posisi mouse pada slider
        value = (mouse_pos[0] - slider_rect.x) / slider_rect.width
        value = max(0, min(1, value)) # Batasi antara 0 dan 1
        self.color[self.active_slider] = int(value * 255)

    def draw(self, screen):
        # Latar belakang
        pygame.draw.rect(screen, DARK_GREY, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 1)

        # Kotak preview warna
        preview_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 10, 50, 20)
        pygame.draw.rect(screen, self.color, preview_rect)

        # Label RGB
        rgb_text = self.font.render(f"({self.color[0]}, {self.color[1]}, {self.color[2]})", True, WHITE)
        screen.blit(rgb_text, (self.rect.x + 70, self.rect.y + 12))

        # Sliders
        labels = ["R", "G", "B"]
        for i, slider_rect in enumerate(self.sliders):
            pygame.draw.rect(screen, GREY, slider_rect)
            
            handle_pos = slider_rect.x + int((self.color[i] / 255) * slider_rect.width)
            handle_rect = pygame.Rect(handle_pos - 3, slider_rect.y - 2, 6, slider_rect.height + 4)
            pygame.draw.rect(screen, LIGHT_GREY, handle_rect)
            
            label_surf = self.font.render(labels[i], True, WHITE)
            screen.blit(label_surf, (slider_rect.right + 10, slider_rect.y))
        
        # Tombol OK
        pygame.draw.rect(screen, GREY, self.ok_button_rect)
        ok_text = self.font.render("OK", True, WHITE)
        screen.blit(ok_text, (self.ok_button_rect.centerx - 10, self.ok_button_rect.centery - 8))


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

        # --- Integrasi ColorPicker ---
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

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if x < GRID_WIDTH * CELL_SIZE and y < GRID_HEIGHT * CELL_SIZE:
                grid_x, grid_y = x // CELL_SIZE, y // CELL_SIZE
                if event.button == 1: self.grid_data[grid_y][grid_x] = self.selected_color_index
                elif event.button == 3: self.grid_data[grid_y][grid_x] = 0
            
            for i, _ in enumerate(self.current_palette):
                if self.get_palette_rect(i).collidepoint(event.pos) and event.button == 1:
                    self.selected_color_index = i + 1
                    current_time = pygame.time.get_ticks()
                    if current_time - self.last_click_time < 300: # Double click
                        self.editing_color_index = i
                        picker_pos = self.get_palette_rect(i).topright
                        self.color_picker = ColorPicker(picker_pos[0] + 5, picker_pos[1], self.current_palette[i])
                    self.last_click_time = current_time

    def get_palette_rect(self, index):
        return pygame.Rect(GRID_WIDTH * CELL_SIZE + 10, 100 + index * 35, 25, 25)

    def draw(self):
        self.screen.fill(BLACK)
        self.draw_grid()
        self.draw_ui()
        if self.color_picker: self.color_picker.draw(self.screen)
        pygame.display.flip()

    def draw_grid(self):
        for y, row in enumerate(self.grid_data):
            for x, cell_value in enumerate(row):
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                color = WHITE
                if cell_value > 0 and cell_value <= len(self.current_palette):
                    color = self.current_palette[cell_value - 1]
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, LIGHT_GREY, rect, 1)

    def draw_ui(self):
        ui_panel = pygame.Rect(GRID_WIDTH * CELL_SIZE, 0, 250, SCREEN_HEIGHT)
        pygame.draw.rect(self.screen, GREY, ui_panel)

        animal_name = self.animal_list[self.current_animal_index]
        sprite_type = self.sprite_keys[self.current_sprite_type_index]
        
        texts = [f"Hewan: {animal_name}", f"Animasi: {sprite_type}"]
        for i, text in enumerate(texts):
            self.screen.blit(self.font.render(text, True, WHITE), (GRID_WIDTH * CELL_SIZE + 10, 20 + i * 30))

        self.screen.blit(self.font.render("Palet (klik 2x u/ edit):", True, WHITE), (GRID_WIDTH * CELL_SIZE + 10, 75))
        for i, color in enumerate(self.current_palette):
            palette_rect = self.get_palette_rect(i)
            pygame.draw.rect(self.screen, color, palette_rect)
            if (i + 1) == self.selected_color_index:
                pygame.draw.rect(self.screen, YELLOW, palette_rect, 2)
        
        help_texts = ["Panah: Ganti Hewan/Animasi", "Klik Kiri/Kanan: Gambar/Hapus", "S: Simpan"]
        for i, text in enumerate(help_texts):
            self.screen.blit(self.font.render(text, True, WHITE), (10, GRID_HEIGHT * CELL_SIZE + 10 + i * 20))

    def run(self):
        running = True
        while running:
            running = self.handle_input()
            self.draw()
            self.clock.tick(30)
        pygame.quit()

if __name__ == '__main__':
    editor = SpriteEditor()
    editor.run()