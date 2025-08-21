# src/sprite_editor/ui.py

import pygame
from .config import *

def draw_grid(screen, grid_data, palette):
    # ... (fungsi ini tidak berubah)
    for y, row in enumerate(grid_data):
        for x, cell_value in enumerate(row):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            color = WHITE
            if cell_value > 0 and cell_value <= len(palette):
                color = palette[cell_value - 1]
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, LIGHT_GREY, rect, 1)

# --- FUNGSI BARU UNTUK MENGGAMBAR SELEKSI ---
def draw_selection_rect(screen, start_pos, end_pos):
    """Menggambar persegi semi-transparan untuk menunjukkan area seleksi."""
    x1 = min(start_pos[0], end_pos[0]) * CELL_SIZE
    y1 = min(start_pos[1], end_pos[1]) * CELL_SIZE
    x2 = max(start_pos[0], end_pos[0]) * CELL_SIZE
    y2 = max(start_pos[1], end_pos[1]) * CELL_SIZE
    
    width = (x2 - x1) + CELL_SIZE
    height = (y2 - y1) + CELL_SIZE
    
    # Buat permukaan semi-transparan
    selection_surface = pygame.Surface((width, height), pygame.SRCALPHA)
    selection_surface.fill((0, 100, 255, 100)) # Biru semi-transparan
    pygame.draw.rect(selection_surface, (255, 255, 255, 200), selection_surface.get_rect(), 1) # Border putih
    
    screen.blit(selection_surface, (x1, y1))
# --- AKHIR FUNGSI BARU ---

def draw_ui_panel(screen, editor):
    # ... (fungsi ini tidak berubah)
    ui_panel = pygame.Rect(GRID_WIDTH * CELL_SIZE, 0, 250, SCREEN_HEIGHT)
    pygame.draw.rect(screen, GREY, ui_panel)

    animal_name = editor.animal_list[editor.current_animal_index]
    sprite_type = editor.sprite_keys[editor.current_sprite_type_index]
    
    texts = [f"Hewan: {animal_name}", f"Animasi: {sprite_type}"]
    for i, text in enumerate(texts):
        screen.blit(editor.font.render(text, True, WHITE), (GRID_WIDTH * CELL_SIZE + 10, 20 + i * 30))

    screen.blit(editor.font.render("Palet (klik 2x u/ edit):", True, WHITE), (GRID_WIDTH * CELL_SIZE + 10, 75))
    for i, color in enumerate(editor.current_palette):
        palette_rect = get_palette_rect(i)
        pygame.draw.rect(screen, color, palette_rect)
        if (i + 1) == editor.selected_color_index:
            pygame.draw.rect(screen, YELLOW, palette_rect, 2)
    
       # --- PERUBAHAN DI SINI ---
    help_texts = [
        "Panah: Ganti Hewan/Animasi", 
        "Klik Kiri/Kanan: Gambar/Hapus", 
        "S: Simpan", 
        "Ctrl+Drag: Pilih", 
        "Ctrl+C/V: Salin/Tempel",
        "Ctrl+Z: Undo",
        "Ctrl+Y: Redo"
    ]
    # --- AKHIR PERUBAHAN ---
    
    for i, text in enumerate(help_texts):
        screen.blit(editor.font.render(text, True, WHITE), (10, GRID_HEIGHT * CELL_SIZE + 10 + i * 20))


def get_palette_rect(index):
    # ... (fungsi ini tidak berubah)
    return pygame.Rect(GRID_WIDTH * CELL_SIZE + 10, 100 + index * 35, 25, 25)