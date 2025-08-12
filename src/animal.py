# src/animal.py (Versi Diperbarui untuk Gerakan Halus)

import random
import pygame
import math
from config import WORLD_WIDTH, WORLD_HEIGHT, ANIMAL_SPECIES

class Animal:
    def __init__(self, x, y, species):
        # Koordinat tile (logika)
        self.x = x
        self.y = y
        self.species = species
        
        # Koordinat pixel (visual) untuk gerakan halus
        self.pixel_x = float(x)
        self.pixel_y = float(y)

        # Target dan status gerakan
        self.target_x = x
        self.target_y = y
        self.is_moving = False
        self.speed = 0.04 # Kecepatan gerak (tile per frame)

    def update(self, world_data):
        """
        Memperbarui posisi hewan setiap frame untuk menciptakan gerakan yang halus.
        """
        if self.is_moving:
            # Hitung arah ke target
            dx = self.target_x - self.pixel_x
            dy = self.target_y - self.pixel_y
            distance = math.sqrt(dx**2 + dy**2)

            # Jika sudah sangat dekat dengan target, langsung pindah dan berhenti
            if distance < self.speed:
                self.pixel_x = float(self.target_x)
                self.pixel_y = float(self.target_y)
                self.x = self.target_x
                self.y = self.target_y
                self.is_moving = False
            else:
                # Bergerak ke arah target
                self.pixel_x += (dx / distance) * self.speed
                self.pixel_y += (dy / distance) * self.speed
        else:
            # Peluang untuk memulai gerakan baru
            if random.random() < 0.01: # 1% kemungkinan untuk bergerak setiap frame
                self.find_new_target(world_data)

    def find_new_target(self, world_data):
        """Mencari tile target baru yang valid untuk bergerak."""
        move_x = random.randint(-1, 1)
        move_y = random.randint(-1, 1)

        # Tidak bergerak jika diam
        if move_x == 0 and move_y == 0:
            return

        new_target_x = self.x + move_x
        new_target_y = self.y + move_y

        # Cek batas dunia dan apakah tile bisa diinjak
        if 0 <= new_target_x < WORLD_WIDTH and 0 <= new_target_y < WORLD_HEIGHT:
            biome_type = world_data[new_target_x][new_target_y]
            if biome_type in [3, 4]: # Hanya bergerak ke Forest atau Grassland
                self.target_x = new_target_x
                self.target_y = new_target_y
                self.is_moving = True

    def draw(self, screen, camera):
        """
        Menggambar hewan dengan outline dan beberapa warna.
        Menggunakan pixel_x dan pixel_y untuk posisi yang halus.
        """
        if camera.tile_size < 8:
            return

        # Cek apakah hewan berada dalam pandangan kamera
        if not (camera.x <= self.pixel_x < camera.x + camera.get_visible_tiles_x() and \
                camera.y <= self.pixel_y < camera.y + camera.get_visible_tiles_y()):
            return

        species_config = ANIMAL_SPECIES[self.species]
        colors = species_config["colors"]
        outline_color = species_config["outline_color"]
        sprite_grid = species_config.get("sprite")

        if not sprite_grid:
            return

        sprite_height = len(sprite_grid)
        sprite_width = len(sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5)

        # Gunakan pixel_x dan pixel_y untuk posisi yang mulus
        start_screen_x = (self.pixel_x - camera.x) * camera.tile_size + (camera.tile_size - sprite_width * pixel_size) / 2
        start_screen_y = (self.pixel_y - camera.y) * camera.tile_size + (camera.tile_size - sprite_height * pixel_size) / 2

        def draw_pixel(col_idx, row_idx, color):
            pixel_x = start_screen_x + col_idx * pixel_size
            pixel_y = start_screen_y + row_idx * pixel_size
            rect = pygame.Rect(pixel_x, pixel_y, pixel_size, pixel_size)
            pygame.draw.rect(screen, color, rect)

        # Gambar outline
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value != 0:
                    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                        nx, ny = col_idx + dx, row_idx + dy
                        if not (0 <= nx < sprite_width and 0 <= ny < sprite_height and sprite_grid[ny][nx] != 0):
                            continue
                        
                        outline_x = start_screen_x + (col_idx + 0.5 + dx * 0.5) * pixel_size - pixel_size/2
                        outline_y = start_screen_y + (row_idx + 0.5 + dy * 0.5) * pixel_size - pixel_size/2
                        rect = pygame.Rect(outline_x, outline_y, pixel_size, pixel_size)
                        pygame.draw.rect(screen, outline_color, rect)

        # Gambar isi tubuh hewan
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value > 0:
                    color_index = pixel_value - 1
                    if color_index < len(colors):
                        draw_pixel(col_idx, row_idx, colors[color_index])