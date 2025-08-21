# src/sprite_editor/clipboard_handler.py

import pygame
from .config import GRID_WIDTH, GRID_HEIGHT, CELL_SIZE

def copy_selection_to_clipboard(state):
    """Menyalin area yang dipilih ke clipboard state."""
    if not state.selection_start or not state.selection_end:
        return
        
    x1 = min(state.selection_start[0], state.selection_end[0])
    y1 = min(state.selection_start[1], state.selection_end[1])
    x2 = max(state.selection_start[0], state.selection_end[0])
    y2 = max(state.selection_start[1], state.selection_end[1])

    clipboard_data = []
    for y in range(y1, y2 + 1):
        row = [state.grid_data[y][x] for x in range(x1, x2 + 1) if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT]
        clipboard_data.append(row)
    
    state.clipboard = clipboard_data
    print("Piksel disalin ke clipboard!")

def paste_from_clipboard(state):
    """Menempelkan data dari clipboard ke posisi mouse."""
    if not state.clipboard:
        return False

    mouse_x, mouse_y = pygame.mouse.get_pos()
    start_x, start_y = mouse_x // CELL_SIZE, mouse_y // CELL_SIZE
    
    for r, row_data in enumerate(state.clipboard):
        for c, cell_value in enumerate(row_data):
            paste_x, paste_y = start_x + c, start_y + r
            if 0 <= paste_x < GRID_WIDTH and 0 <= paste_y < GRID_HEIGHT:
                state.grid_data[paste_y][paste_x] = cell_value
    
    print("Piksel ditempel dari clipboard!")
    return True