# src/sprite_editor/ui.py

import pygame
from ..config.loader import BIOME_DATA
from .config import CELL_SIZE, LIGHT_GREY, GREY, YELLOW, BLUE, WHITE

def draw_grid(screen, state):
    """Menggambar grid sprite ke layar."""
    grid_surface = pygame.Surface((state.grid_width * CELL_SIZE, state.grid_height * CELL_SIZE), pygame.SRCALPHA)
    grid_surface.fill(state.background_color)

    for y, row in enumerate(state.grid_data):
        for x, cell_value in enumerate(row):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if cell_value > 0 and cell_value <= len(state.current_palette):
                color = state.current_palette[cell_value - 1]
                cell_surface = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
                cell_surface.fill(color)
                grid_surface.blit(cell_surface, rect.topleft)

            pygame.draw.rect(grid_surface, LIGHT_GREY, rect, 1)

    screen.blit(grid_surface, (0, 0))

def draw_selection_rect(screen, start_pos, end_pos):
    """Menggambar persegi semi-transparan untuk menunjukkan area seleksi."""
    x1 = min(start_pos[0], end_pos[0]) * CELL_SIZE
    y1 = min(start_pos[1], end_pos[1]) * CELL_SIZE
    x2 = max(start_pos[0], end_pos[0]) * CELL_SIZE
    y2 = max(start_pos[1], end_pos[1]) * CELL_SIZE
    
    width = (x2 - x1) + CELL_SIZE
    height = (y2 - y1) + CELL_SIZE
    
    selection_surface = pygame.Surface((width, height), pygame.SRCALPHA)
    selection_surface.fill((0, 100, 255, 100))
    pygame.draw.rect(selection_surface, (255, 255, 255, 200), selection_surface.get_rect(), 1)
    
    screen.blit(selection_surface, (x1, y1))

def draw_ui_panel(screen, state, font):
    """Menggambar panel UI di sisi kanan editor."""
    ui_panel = pygame.Rect(state.grid_width * CELL_SIZE, 0, 250, screen.get_height())
    pygame.draw.rect(screen, GREY, ui_panel)

    if state.is_editing_animal:
        display_name = state.animal_list[state.current_index]
        sprite_type = state.sprite_keys[state.current_sprite_type_index]
        texts = [f"Hewan: {display_name}", f"Animasi: {sprite_type}"]
    else:
        biome_id = state.biome_list[state.current_index]
        biome_name = BIOME_DATA.get(biome_id, {}).get("name", "Unknown")
        texts = [f"Bioma: {biome_name} ({biome_id})"]
        
    for i, text in enumerate(texts):
        screen.blit(font.render(text, True, WHITE), (state.grid_width * CELL_SIZE + 10, 20 + i * 30))

    screen.blit(font.render("Palet (klik 2x u/ edit):", True, WHITE), (state.grid_width * CELL_SIZE + 10, 75))
    for i, color in enumerate(state.current_palette):
        palette_rect = get_palette_rect(state, i)
        pygame.draw.rect(screen, color, palette_rect)
        if (i + 1) == state.selected_color_index:
            pygame.draw.rect(screen, YELLOW, palette_rect, 2)

    screen.blit(font.render("Background (B):", True, WHITE), (state.grid_width * CELL_SIZE + 10, 100 + len(state.current_palette) * 35))
    
    bg_rect = get_background_rect(state) 
    pygame.draw.rect(screen, state.background_color, bg_rect)
    if state.is_editing_background:
        pygame.draw.rect(screen, BLUE, bg_rect, 2)

def draw_bottom_panel(screen, state, font):
    """Menggambar panel bantuan di bagian bawah."""
    help_texts = [
        "TAB: Ganti Mode",
        "Panah Kiri/Kanan: Ganti",
        "Panah Atas/Bawah: Ganti Animasi (Hewan)", 
        "Klik Kiri/Kanan: Gambar/Hapus",
        "B: Ganti Background",
        "S: Simpan", 
        "Ctrl+Drag: Pilih (Hewan)",
        "Ctrl+C/V: Salin/Tempel (Hewan)",
        "Ctrl+Z: Undo",
        "Ctrl+Y: Redo"
    ]
    for i, text in enumerate(help_texts):
        screen.blit(font.render(text, True, WHITE), (10, state.grid_height * CELL_SIZE + 10 + i * 20))

def get_palette_rect(state, index):
    """Mendapatkan persegi untuk warna palet berdasarkan indeksnya."""
    return pygame.Rect(state.grid_width * CELL_SIZE + 10, 100 + index * 35, 25, 25)

def get_background_rect(state):
    """Mendapatkan persegi untuk tombol warna background."""
    y_pos = 100 + len(state.current_palette) * 35 + 25 
    return pygame.Rect(state.grid_width * CELL_SIZE + 10, y_pos, 25, 25)