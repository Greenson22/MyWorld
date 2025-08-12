# renderer.py

import pygame
# Impor semua konfigurasi, terutama TILE_SIZE dan BIOME_COLORS
from config import *

def draw_world(screen, world_data):
    """Menggambar dunia ke layar berdasarkan data yang dihasilkan."""
    for x in range(WORLD_WIDTH):
        for y in range(WORLD_HEIGHT):
            biome_type = world_data[x][y]
            color = BIOME_COLORS.get(biome_type, (0, 0, 0)) # Default hitam jika error
            
            rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, color, rect)