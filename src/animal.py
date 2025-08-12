# src/animal.py

import random
import pygame
from config import WORLD_WIDTH, WORLD_HEIGHT, ANIMAL_SPECIES

class Animal:
    def __init__(self, x, y, species):
        self.x = x
        self.y = y
        self.species = species
        # Hapus 'symbol', karena kita akan menggambar langsung
        # self.symbol = symbol 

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
        Menggambar representasi visual hewan di layar.
        """
        # Hanya render jika tile cukup besar
        if camera.tile_size < 5:
            return

        # Cek apakah hewan berada dalam pandangan kamera
        if not (camera.x <= self.x < camera.x + camera.get_visible_tiles_x() and \
                camera.y <= self.y < camera.y + camera.get_visible_tiles_y()):
            return

        screen_x = (self.x - camera.x) * camera.tile_size
        screen_y = (self.y - camera.y) * camera.tile_size
        
        # Ambil warna dari konfigurasi
        color = ANIMAL_SPECIES[self.species]["color"]
        
        # Gambar hewan sebagai lingkaran di tengah tile
        center_x = screen_x + camera.tile_size / 2
        center_y = screen_y + camera.tile_size / 2
        radius = camera.tile_size / 3 # Ukuran radius hewan
        
        pygame.draw.circle(screen, color, (center_x, center_y), radius)