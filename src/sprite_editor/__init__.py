# src/sprite_editor/__init__.py

import pygame
from .config import FONT_SIZE, BLACK, CELL_SIZE, UI_PANEL_WIDTH, BOTTOM_PANEL_HEIGHT
from .state import EditorState
from .file_handler import load_data
from .history_handler import HistoryHandler
from .input_handler import InputHandler
from .ui import draw_grid, draw_ui_panel, draw_selection_rect, draw_bottom_panel

class SpriteEditor:
    def __init__(self):
        pygame.init()
        self.state = EditorState()
        self.history = HistoryHandler()
        self.input_handler = InputHandler(self.state, self.history, self)

        self.update_screen_size()
        
        pygame.display.set_caption("Multi Editor (Hewan & Dunia)")
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.clock = pygame.time.Clock()

        load_data(self.state, self.history)

    def update_screen_size(self):
        """Perbarui ukuran jendela berdasarkan ukuran grid saat ini."""
        width = self.state.grid_width * CELL_SIZE + UI_PANEL_WIDTH
        height = self.state.grid_height * CELL_SIZE + BOTTOM_PANEL_HEIGHT
        self.screen = pygame.display.set_mode((width, height))

    def run(self):
        running = True
        while running:
            running = self.input_handler.handle_events()
            self.draw()
            self.clock.tick(60)
        pygame.quit()

    def draw(self):
        self.screen.fill(BLACK) 
        
        # --- PERBAIKAN URUTAN PENGGAMBARAN ---
        # 1. Gambar grid (kanvas utama)
        draw_grid(self.screen, self.state)
        
        # 2. Gambar area seleksi (di atas grid)
        if self.state.selection_start and self.state.selection_end:
            draw_selection_rect(self.screen, self.state.selection_start, self.state.selection_end)

        # 3. Gambar panel UI bagian bawah (di atas grid)
        draw_bottom_panel(self.screen, self.state, self.font)
        
        # 4. Gambar panel UI kanan (di atas semua elemen lain)
        draw_ui_panel(self.screen, self.state, self.font)

        # 5. Gambar color picker (di atas semua elemen)
        if self.state.color_picker:
            self.state.color_picker.draw(self.screen)
            
        pygame.display.flip()

def run_editor():
    """Fungsi utama untuk membuat instance dan menjalankan editor."""
    editor = SpriteEditor()
    editor.run()