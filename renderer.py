# renderer.py (Versi Diperbarui)

import pygame
from config import BIOME_COLORS, WORLD_WIDTH, WORLD_HEIGHT

def draw_world(screen, world_data, camera):
    """Menggambar bagian dunia yang terlihat oleh kamera."""
    
    # Tentukan tile mana yang harus digambar berdasarkan posisi dan zoom kamera
    start_col = int(camera.x)
    end_col = start_col + int(camera.get_visible_tiles_x()) + 2
    
    start_row = int(camera.y)
    end_row = start_row + int(camera.get_visible_tiles_y()) + 2

    # Loop hanya pada tile yang terlihat
    for x in range(start_col, end_col):
        for y in range(start_row, end_row):
            # Pastikan tidak menggambar di luar batas dunia
            if 0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT:
                
                # Ubah koordinat dunia ke koordinat layar
                screen_x = (x - camera.x) * camera.tile_size
                screen_y = (y - camera.y) * camera.tile_size
                
                biome_type = world_data[x][y]
                color = BIOME_COLORS.get(biome_type, (0, 0, 0))
                
                rect = pygame.Rect(screen_x, screen_y, camera.tile_size, camera.tile_size)
                pygame.draw.rect(screen, color, rect)