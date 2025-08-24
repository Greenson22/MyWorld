# src/sprite_editor/ui.py

import pygame
from ..config.loader import BIOME_DATA, ANIMAL_SPECIES
from .config import (
    CELL_SIZE,
    TOOLBAR_HEIGHT,
    SIDEBAR_WIDTH,
    STATUS_BAR_HEIGHT,
    PANEL_BG,
    TEXT_COLOR,
    ACCENT_COLOR,
    BORDER_COLOR,
    HIGHLIGHT_COLOR,
    YELLOW,
    LIGHT_GREY
)

def draw_grid(screen, state, font):
    """Menggambar grid sprite ke layar."""
    grid_surface = pygame.Surface(
        (state.grid_width * CELL_SIZE, state.grid_height * CELL_SIZE), pygame.SRCALPHA
    )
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

    screen.blit(grid_surface, (0, TOOLBAR_HEIGHT))
    
    # Gambar koordinat di samping kanvas
    # PERUBAHAN: Hapus teks bantuan dan koordinat dari sini

def draw_selection_rect(screen, state):
    """Menggambar persegi semi-transparan untuk menunjukkan area seleksi."""
    if not state.selection_start or not state.selection_end: return
    
    x1 = min(state.selection_start[0], state.selection_end[0]) * CELL_SIZE
    y1 = min(state.selection_start[1], state.selection_end[1]) * CELL_SIZE
    x2 = max(state.selection_start[0], state.selection_end[0]) * CELL_SIZE
    y2 = max(state.selection_start[1], state.selection_end[1]) * CELL_SIZE
    
    width = (x2 - x1) + CELL_SIZE
    height = (y2 - y1) + CELL_SIZE
    
    selection_surface = pygame.Surface((width, height), pygame.SRCALPHA)
    selection_surface.fill((0, 100, 255, 100))
    pygame.draw.rect(selection_surface, (255, 255, 255, 200), selection_surface.get_rect(), 1)
    
    screen.blit(selection_surface, (x1, y1 + TOOLBAR_HEIGHT))

def draw_ui(screen, state, font, status_message):
    """Menggambar semua elemen UI dalam satu fungsi."""
    draw_top_toolbar(screen, state, font)
    draw_sidebar(screen, state, font)
    draw_status_bar(screen, font, status_message)

def draw_top_toolbar(screen, state, font):
    """Menggambar toolbar di bagian atas."""
    toolbar_rect = pygame.Rect(0, 0, screen.get_width(), TOOLBAR_HEIGHT)
    pygame.draw.rect(screen, PANEL_BG, toolbar_rect)
    pygame.draw.rect(screen, BORDER_COLOR, toolbar_rect, 1)

    # Tombol Mode
    mode_text = "Mode: Hewan" if state.is_editing_animal else "Mode: Dunia"
    draw_button(screen, get_mode_button_rect(), mode_text, font, ACCENT_COLOR)

    # Tombol Simpan
    draw_button(screen, get_save_button_rect(), "Simpan", font, ACCENT_COLOR)

    # Teks Info
    info_text = ""
    if state.is_editing_animal:
        info_text = f"Hewan: {state.animal_list[state.current_index]} - Animasi: {state.sprite_keys[state.current_sprite_type_index]}"
    else:
        biome_id = state.biome_list[state.current_index]
        biome_name = BIOME_DATA.get(biome_id, {}).get("name", "Unknown")
        info_text = f"Bioma: {biome_name}"
    
    info_surface = font.render(info_text, True, TEXT_COLOR)
    # PERBAIKAN: Posisikan info_text di sebelah kanan tombol Save
    info_rect = info_surface.get_rect(left=get_save_button_rect().right + 20, centery=TOOLBAR_HEIGHT / 2)
    screen.blit(info_surface, info_rect)

def draw_sidebar(screen, state, font):
    """Menggambar panel samping di kanan."""
    sidebar_rect = pygame.Rect(state.grid_width * CELL_SIZE, TOOLBAR_HEIGHT, SIDEBAR_WIDTH, screen.get_height() - TOOLBAR_HEIGHT - STATUS_BAR_HEIGHT)
    pygame.draw.rect(screen, PANEL_BG, sidebar_rect)
    pygame.draw.rect(screen, BORDER_COLOR, sidebar_rect, 1)
    
    margin_x = sidebar_rect.x + 20
    current_y = sidebar_rect.y + 20

    # Palet
    screen.blit(font.render("Palet:", True, TEXT_COLOR), (margin_x, current_y))
    current_y += 30
    for i, color in enumerate(state.current_palette):
        palette_rect = get_palette_rect(state, i)
        pygame.draw.rect(screen, color, palette_rect)
        if (i + 1) == state.selected_color_index:
            pygame.draw.rect(screen, YELLOW, palette_rect, 2)
    current_y += (len(state.current_palette) * 35)

    # Background
    screen.blit(font.render("Background (B):", True, TEXT_COLOR), (margin_x, current_y))
    current_y += 30
    bg_rect = get_background_rect(state) 
    pygame.draw.rect(screen, state.background_color, bg_rect)
    if state.is_editing_background:
        pygame.draw.rect(screen, HIGHLIGHT_COLOR, bg_rect, 2)
    current_y += 50
    
    # Bantuan
    help_texts = [
        "Ctrl+Z: Undo", "Ctrl+Y: Redo",
        "Panah: Ganti item/animasi",
        "L. Klik: Gambar", "R. Klik: Hapus",
        "Ctrl+Drag: Pilih (Hanya Hewan)",
        "Ctrl+C/V: Salin/Tempel"
    ]
    screen.blit(font.render("Bantuan:", True, TEXT_COLOR), (margin_x, current_y))
    current_y += 30
    for text in help_texts:
        screen.blit(font.render(text, True, TEXT_COLOR), (margin_x, current_y))
        current_y += 25

def draw_status_bar(screen, font, message):
    """Menggambar panel status di bagian bawah."""
    status_rect = pygame.Rect(0, screen.get_height() - STATUS_BAR_HEIGHT, screen.get_width(), STATUS_BAR_HEIGHT)
    pygame.draw.rect(screen, PANEL_BG, status_rect)
    pygame.draw.rect(screen, BORDER_COLOR, status_rect, 1)

    status_surface = font.render(message, True, TEXT_COLOR)
    screen.blit(status_surface, (10, status_rect.y + 5))

def draw_button(screen, rect, text, font, color):
    """Fungsi pembantu untuk menggambar tombol."""
    pygame.draw.rect(screen, color, rect, border_radius=5)
    text_surface = font.render(text, True, TEXT_COLOR)
    text_rect = text_surface.get_rect(center=rect.center)
    screen.blit(text_surface, text_rect)

def get_mode_button_rect():
    return pygame.Rect(10, 10, 150, 30)

def get_save_button_rect():
    return pygame.Rect(170, 10, 100, 30)
    
def get_palette_rect(state, index):
    return pygame.Rect(state.grid_width * CELL_SIZE + 20, 100 + index * 35, 25, 25)

def get_background_rect(state):
    y_pos = 100 + len(state.current_palette) * 35 + 25 
    return pygame.Rect(state.grid_width * CELL_SIZE + 20, y_pos, 25, 25)