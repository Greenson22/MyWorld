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
        Menggambar hewan menggunakan sprite pixel art yang telah ditentukan.
        """
        if camera.tile_size < 5:
            return

        if not (camera.x <= self.x < camera.x + camera.get_visible_tiles_x() and \
                camera.y <= self.y < camera.y + camera.get_visible_tiles_y()):
            return

        # Ambil data sprite dan warna dari konfigurasi
        species_config = ANIMAL_SPECIES[self.species]
        color = species_config["color"]
        sprite_grid = species_config.get("sprite")

        if not sprite_grid:
            return

        # Tentukan ukuran setiap "pixel" dari sprite berdasarkan ukuran tile
        sprite_height = len(sprite_grid)
        sprite_width = len(sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height)

        # Cari titik awal (pojok kiri atas) untuk menggambar sprite agar tetap di tengah tile
        start_screen_x = (self.x - camera.x) * camera.tile_size + (camera.tile_size - sprite_width * pixel_size) / 2
        start_screen_y = (self.y - camera.y) * camera.tile_size + (camera.tile_size - sprite_height * pixel_size) / 2

        # Loop melalui grid sprite dan gambar setiap pixel
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value == 1:
                    # Hitung posisi pixel di layar
                    pixel_x = start_screen_x + col_idx * pixel_size
                    pixel_y = start_screen_y + row_idx * pixel_size
                    
                    # Gambar pixel sebagai persegi kecil
                    rect = pygame.Rect(pixel_x, pixel_y, pixel_size, pixel_size)
                    pygame.draw.rect(screen, color, rect)