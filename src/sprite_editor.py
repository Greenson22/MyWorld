# src/sprite_editor.py

import pygame
import json
import os
from config.loader import ANIMAL_SPECIES

# --- Konfigurasi ---
CELL_SIZE = 20
GRID_WIDTH, GRID_HEIGHT = 12, 12
SCREEN_WIDTH = GRID_WIDTH * CELL_SIZE + 200
SCREEN_HEIGHT = GRID_HEIGHT * CELL_SIZE + 100
FONT_SIZE = 20

# --- Warna ---
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
LIGHT_GREY = (200, 200, 200)
GREY = (100, 100, 100)

class SpriteEditor:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Sprite Editor Hewan")
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.clock = pygame.time.Clock()

        self.animal_list = list(ANIMAL_SPECIES.keys())
        self.current_animal_index = 0
        self.sprite_keys = ["idle", "walk"] # Kunci untuk menyimpan, sesuai dengan JSON
        self.current_sprite_type_index = 0

        self.grid_data = [[0] * GRID_WIDTH for _ in range(GRID_HEIGHT)]
        self.current_palette = []
        self.selected_color_index = 1

        self.load_current_animal_sprite()

    def load_current_animal_sprite(self):
        """Memuat data sprite dan palet dari hewan yang dipilih."""
        animal_name = self.animal_list[self.current_animal_index]
        
        # ANIMAL_SPECIES menyimpan sprites sebagai list, jadi kita gunakan index
        self.grid_data = ANIMAL_SPECIES[animal_name]["sprites"][self.current_sprite_type_index]
        self.current_palette = ANIMAL_SPECIES[animal_name]["palettes"][0]["colors"]

    def save_current_animal_sprite(self):
        """Menyimpan data sprite kembali ke file JSON."""
        animal_name = self.animal_list[self.current_animal_index]
        sprite_key = self.sprite_keys[self.current_sprite_type_index] # 'idle' atau 'walk'
        filepath = os.path.join("src/animal_configs", f"{animal_name.lower()}.json")

        try:
            with open(filepath, 'r') as f:
                data = json.load(f)

            # Update dictionary di file JSON menggunakan kunci string
            if isinstance(data.get("sprites"), dict):
                data["sprites"][sprite_key] = self.grid_data
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"Berhasil menyimpan sprite untuk {animal_name} ({sprite_key}) ke {filepath}")

        except Exception as e:
            print(f"Gagal menyimpan file: {e}")

    def draw_grid(self):
        """Menggambar grid sprite dan garisnya."""
        for y, row in enumerate(self.grid_data):
            for x, cell_value in enumerate(row):
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                color = WHITE
                if cell_value > 0 and cell_value <= len(self.current_palette):
                    color = self.current_palette[cell_value - 1]
                
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, LIGHT_GREY, rect, 1)

    def draw_ui(self):
        """Menggambar elemen UI seperti teks dan palet warna."""
        ui_panel = pygame.Rect(GRID_WIDTH * CELL_SIZE, 0, 200, SCREEN_HEIGHT)
        pygame.draw.rect(self.screen, GREY, ui_panel)

        animal_name = self.animal_list[self.current_animal_index]
        sprite_type = self.sprite_keys[self.current_sprite_type_index]
        
        animal_text = self.font.render(f"Hewan: {animal_name}", True, WHITE)
        sprite_text = self.font.render(f"Animasi: {sprite_type}", True, WHITE)
        self.screen.blit(animal_text, (GRID_WIDTH * CELL_SIZE + 10, 20))
        self.screen.blit(sprite_text, (GRID_WIDTH * CELL_SIZE + 10, 50))

        self.font.render("Palet:", True, WHITE)
        for i, color in enumerate(self.current_palette):
            palette_rect = pygame.Rect(GRID_WIDTH * CELL_SIZE + 10, 100 + i * 30, 25, 25)
            pygame.draw.rect(self.screen, color, palette_rect)
            if (i + 1) == self.selected_color_index:
                pygame.draw.rect(self.screen, (255, 255, 0), palette_rect, 2)
        
        help_texts = [
            "Panah Kiri/Kanan: Ganti Hewan",
            "Panah Atas/Bawah: Ganti Animasi",
            "Klik Kiri: Gambar",
            "Klik Kanan: Hapus",
            "S: Simpan"
        ]
        for i, text in enumerate(help_texts):
            help_surf = self.font.render(text, True, WHITE)
            self.screen.blit(help_surf, (10, GRID_HEIGHT * CELL_SIZE + 10 + i * 20))


    def run(self):
        """Loop utama aplikasi."""
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.current_animal_index = (self.current_animal_index - 1) % len(self.animal_list)
                        self.load_current_animal_sprite()
                    elif event.key == pygame.K_RIGHT:
                        self.current_animal_index = (self.current_animal_index + 1) % len(self.animal_list)
                        self.load_current_animal_sprite()
                    elif event.key == pygame.K_UP:
                        self.current_sprite_type_index = (self.current_sprite_type_index - 1) % len(self.sprite_keys)
                        self.load_current_animal_sprite()
                    elif event.key == pygame.K_DOWN:
                        self.current_sprite_type_index = (self.current_sprite_type_index + 1) % len(self.sprite_keys)
                        self.load_current_animal_sprite()
                    elif event.key == pygame.K_s:
                        self.save_current_animal_sprite()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    if x < GRID_WIDTH * CELL_SIZE and y < GRID_HEIGHT * CELL_SIZE:
                        grid_x, grid_y = x // CELL_SIZE, y // CELL_SIZE
                        if event.button == 1:
                            self.grid_data[grid_y][grid_x] = self.selected_color_index
                        elif event.button == 3:
                            self.grid_data[grid_y][grid_x] = 0
                    
                    for i, color in enumerate(self.current_palette):
                        palette_rect = pygame.Rect(GRID_WIDTH * CELL_SIZE + 10, 100 + i * 30, 25, 25)
                        if palette_rect.collidepoint(event.pos):
                            self.selected_color_index = i + 1

            self.screen.fill(BLACK)
            self.draw_grid()
            self.draw_ui()

            pygame.display.flip()
            self.clock.tick(30)

        pygame.quit()

if __name__ == '__main__':
    editor = SpriteEditor()
    editor.run()