# src/ui/renderer.py (Versi Diperbarui)

import pygame
from config.world_config import BIOME_COLORS

def draw_world(screen, world_data, camera):
    """Menggambar bagian dunia yang terlihat oleh kamera."""
    start_col = int(camera.x)
    end_col = start_col + int(camera.get_visible_tiles_x()) + 2
    
    start_row = int(camera.y)
    end_row = start_row + int(camera.get_visible_tiles_y()) + 2

    for x in range(start_col, end_col):
        for y in range(start_row, end_row):
            if 0 <= x < len(world_data) and 0 <= y < len(world_data[0]):
                screen_x = (x - camera.x) * camera.tile_size
                screen_y = (y - camera.y) * camera.tile_size
                
                biome_type = world_data[x][y]
                color = BIOME_COLORS.get(biome_type, (0, 0, 0))
                
                # --- PERBAIKAN: Gunakan int() untuk posisi dan tambahkan 1 pada ukuran ---
                # Ini akan membuat tile sedikit tumpang tindih untuk menutupi celah.
                rect = pygame.Rect(int(screen_x), int(screen_y), camera.tile_size + 1, camera.tile_size + 1)
                pygame.draw.rect(screen, color, rect)

# --- FUNGSI draw_animals DIHAPUS DARI SINI ---
# Logika penggambaran hewan telah dipindahkan ke metode Animal.draw()

def draw_ui(screen, camera, font):
    """Menggambar informasi UI seperti koordinat dan zoom."""
    TEXT_COLOR = (255, 255, 255)
    
    coord_text = f"Koordinat (X, Y): ({int(camera.x)}, {int(camera.y)})"
    coord_surface = font.render(coord_text, True, TEXT_COLOR)
    
    zoom_text = f"Zoom (Ukuran Tile): {camera.tile_size}px"
    zoom_surface = font.render(zoom_text, True, TEXT_COLOR)
    
    screen.blit(coord_surface, (10, 10))
    screen.blit(zoom_surface, (10, 30))