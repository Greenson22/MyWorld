# renderer.py (Versi Diperbarui dengan Hewan)

import pygame
from config import BIOME_COLORS, ANIMAL_SPECIES

# Fungsi ini tetap sama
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
                
                rect = pygame.Rect(screen_x, screen_y, camera.tile_size, camera.tile_size)
                pygame.draw.rect(screen, color, rect)

def draw_animals(screen, animals, camera, font):
    """Menggambar hewan yang terlihat oleh kamera."""
    # Hanya render jika tile cukup besar
    if camera.tile_size < 5:
        return

    for animal in animals:
        # Cek apakah hewan berada dalam pandangan kamera
        if camera.x <= animal.x < camera.x + camera.get_visible_tiles_x() and \
           camera.y <= animal.y < camera.y + camera.get_visible_tiles_y():
            
            screen_x = (animal.x - camera.x) * camera.tile_size
            screen_y = (animal.y - camera.y) * camera.tile_size
            
            # Ambil warna dan simbol dari konfigurasi
            species_info = ANIMAL_SPECIES[animal.species]
            color = species_info["color"]
            
            # Render simbol hewan
            symbol_surface = font.render(animal.symbol, True, color)
            # Pusatkan simbol di tengah tile
            text_rect = symbol_surface.get_rect(center=(screen_x + camera.tile_size / 2, screen_y + camera.tile_size / 2))
            
            screen.blit(symbol_surface, text_rect)


def draw_ui(screen, camera, font):
    """Menggambar informasi UI seperti koordinat dan zoom."""
    TEXT_COLOR = (255, 255, 255)
    
    coord_text = f"Koordinat (X, Y): ({int(camera.x)}, {int(camera.y)})"
    coord_surface = font.render(coord_text, True, TEXT_COLOR)
    
    zoom_text = f"Zoom (Ukuran Tile): {camera.tile_size}px"
    zoom_surface = font.render(zoom_text, True, TEXT_COLOR)
    
    screen.blit(coord_surface, (10, 10))
    screen.blit(zoom_surface, (10, 30))