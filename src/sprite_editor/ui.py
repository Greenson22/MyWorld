# src/sprite_editor/ui.py

import pygame
from .config import *

def draw_grid(screen, grid_data, palette):
    for y, row in enumerate(grid_data):
        for x, cell_value in enumerate(row):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            color = WHITE
            if cell_value > 0 and cell_value <= len(palette):
                color = palette[cell_value - 1]
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, LIGHT_GREY, rect, 1)

def draw_ui_panel(screen, editor):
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
    
    help_texts = ["Panah: Ganti Hewan/Animasi", "Klik Kiri/Kanan: Gambar/Hapus", "S: Simpan"]
    for i, text in enumerate(help_texts):
        screen.blit(editor.font.render(text, True, WHITE), (10, GRID_HEIGHT * CELL_SIZE + 10 + i * 20))

def get_palette_rect(index):
    return pygame.Rect(GRID_WIDTH * CELL_SIZE + 10, 100 + index * 35, 25, 25)