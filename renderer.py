# renderer.py (Versi Diperbarui)

import pygame
from config import BIOME_COLORS, WORLD_WIDTH, WORLD_HEIGHT

# Fungsi ini tetap sama
def draw_world(screen, world_data, camera):
    """Menggambar bagian dunia yang terlihat oleh kamera."""
    start_col = int(camera.x)
    end_col = start_col + int(camera.get_visible_tiles_x()) + 2
    
    start_row = int(camera.y)
    end_row = start_row + int(camera.get_visible_tiles_y()) + 2

    for x in range(start_col, end_col):
        for y in range(start_row, end_row):
            if 0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT:
                screen_x = (x - camera.x) * camera.tile_size
                screen_y = (y - camera.y) * camera.tile_size
                
                biome_type = world_data[x][y]
                color = BIOME_COLORS.get(biome_type, (0, 0, 0))
                
                rect = pygame.Rect(screen_x, screen_y, camera.tile_size, camera.tile_size)
                pygame.draw.rect(screen, color, rect)

# --- FUNGSI BARU DI BAWAH INI ---

def draw_ui(screen, camera, font):
    """Menggambar informasi UI seperti koordinat dan zoom."""
    # Warna untuk teks (putih)
    TEXT_COLOR = (255, 255, 255)
    
    # Buat teks untuk koordinat
    coord_text = f"Koordinat (X, Y): ({int(camera.x)}, {int(camera.y)})"
    coord_surface = font.render(coord_text, True, TEXT_COLOR)
    
    # Buat teks untuk level zoom
    zoom_text = f"Zoom (Ukuran Tile): {camera.tile_size}px"
    zoom_surface = font.render(zoom_text, True, TEXT_COLOR)
    
    # Gambar teks ke layar di pojok kiri atas
    screen.blit(coord_surface, (10, 10))
    screen.blit(zoom_surface, (10, 30))