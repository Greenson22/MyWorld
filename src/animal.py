# src/animal.py (Versi Diperbarui)

import random
import pygame
from config import WORLD_WIDTH, WORLD_HEIGHT, ANIMAL_SPECIES

class Animal:
    def __init__(self, x, y, species):
        self.x = x
        self.y = y
        self.species = species

    def move(self, world_data):
        """
        Menggerakkan hewan secara acak ke tile yang bersebelahan.
        Hewan hanya bisa bergerak ke daratan (bukan air).
        """
        if random.random() < 0.98:
            return

        move_x = random.randint(-1, 1)
        move_y = random.randint(-1, 1)

        new_x = self.x + move_x
        new_y = self.y + move_y

        if 0 <= new_x < WORLD_WIDTH and 0 <= new_y < WORLD_HEIGHT:
            biome_type = world_data[new_x][new_y]
            if biome_type in [3, 4]: 
                self.x = new_x
                self.y = new_y
                
    def draw(self, screen, camera):
        """
        Menggambar hewan dengan outline dan beberapa warna.
        """
        if camera.tile_size < 8: # Butuh zoom lebih besar agar detail terlihat
            return

        if not (camera.x <= self.x < camera.x + camera.get_visible_tiles_x() and \
                camera.y <= self.y < camera.y + camera.get_visible_tiles_y()):
            return

        # Ambil data dari konfigurasi
        species_config = ANIMAL_SPECIES[self.species]
        colors = species_config["colors"]
        outline_color = species_config["outline_color"]
        sprite_grid = species_config.get("sprite")

        if not sprite_grid:
            return

        # Tentukan ukuran "pixel" dari sprite
        sprite_height = len(sprite_grid)
        sprite_width = len(sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5) # Pastikan pixel tidak terlalu besar

        # Titik awal untuk menggambar sprite di tengah tile
        start_screen_x = (self.x - camera.x) * camera.tile_size + (camera.tile_size - sprite_width * pixel_size) / 2
        start_screen_y = (self.y - camera.y) * camera.tile_size + (camera.tile_size - sprite_height * pixel_size) / 2

        # Fungsi untuk menggambar satu pixel
        def draw_pixel(col_idx, row_idx, color):
            pixel_x = start_screen_x + col_idx * pixel_size
            pixel_y = start_screen_y + row_idx * pixel_size
            rect = pygame.Rect(pixel_x, pixel_y, pixel_size, pixel_size)
            pygame.draw.rect(screen, color, rect)

        # Gambar outline terlebih dahulu
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value != 0:
                    # Gambar outline di sekitar setiap pixel tubuh
                    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                        # Cek apakah tetangga adalah bagian kosong dari sprite
                        nx, ny = col_idx + dx, row_idx + dy
                        if not (0 <= nx < sprite_width and 0 <= ny < sprite_height and sprite_grid[ny][nx] != 0):
                            continue
                        
                        outline_x = start_screen_x + (col_idx + 0.5 + dx * 0.5) * pixel_size - pixel_size/2
                        outline_y = start_screen_y + (row_idx + 0.5 + dy * 0.5) * pixel_size - pixel_size/2
                        rect = pygame.Rect(outline_x, outline_y, pixel_size, pixel_size)
                        pygame.draw.rect(screen, outline_color, rect)


        # Gambar isi tubuh hewan dengan warna-warni
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value > 0: # 1 untuk warna primer, 2 untuk sekunder, dst.
                    color_index = pixel_value - 1
                    if color_index < len(colors):
                        draw_pixel(col_idx, row_idx, colors[color_index])