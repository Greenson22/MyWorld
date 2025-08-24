# src/sprite_editor/__init__.py

import pygame
from .config import SCREEN_WIDTH, SCREEN_HEIGHT, FONT_SIZE, BLACK
from .state import EditorState
from .file_handler import load_data
from .history_handler import HistoryHandler
from .input_handler import InputHandler
# PERBAIKAN: Impor juga 'draw_biome_preview_grid'
from .ui import draw_grid, draw_ui_panel, draw_selection_rect, draw_biome_preview_grid

class SpriteEditor:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Multi Editor (Hewan & Dunia)")
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.clock = pygame.time.Clock()

        self.state = EditorState()
        self.history = HistoryHandler()
        self.input_handler = InputHandler(self.state, self.history)

        load_data(self.state, self.history)

    def run(self):
        running = True
        while running:
            running = self.input_handler.handle_events()
            self.draw()
            self.clock.tick(60)
        pygame.quit()

    def draw(self):
        self.screen.fill(BLACK) 
        
        # --- PERBAIKAN LOGIKA GAMBAR ---
        # Periksa mode mana yang sedang aktif
        if self.state.is_editing_animal:
            # Jika mode hewan, gambar grid sprite seperti biasa
            draw_grid(self.screen, self.state.grid_data, self.state.current_palette, self.state.background_color)
        else:
            # Jika mode dunia, panggil fungsi baru untuk pratinjau bioma
            draw_biome_preview_grid(self.screen, self.state.current_palette, self.state.background_color)

        # Gambar sisa UI seperti biasa
        if self.state.selection_start and self.state.selection_end:
            draw_selection_rect(self.screen, self.state.selection_start, self.state.selection_end)
            
        draw_ui_panel(self.screen, self.state, self.font)

        if self.state.color_picker:
            self.state.color_picker.draw(self.screen)
            
        pygame.display.flip()

def run_editor():
    """Fungsi utama untuk membuat instance dan menjalankan editor."""
    editor = SpriteEditor()
    editor.run()