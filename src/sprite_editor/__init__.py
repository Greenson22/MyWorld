# src/sprite_editor/__init__.py

import pygame
from .config import FONT_SIZE, BLACK, CELL_SIZE, UI_PANEL_WIDTH, BOTTOM_PANEL_HEIGHT
from .state import EditorState
from .file_handler import load_data
from .history_handler import HistoryHandler
from .input_handler import InputHandler
from .ui import draw_grid, draw_ui_panel, draw_selection_rect

class SpriteEditor:
    def __init__(self):
        pygame.init()
        self.state = EditorState()
        self.history = HistoryHandler()
        # Teruskan instance editor (self) ke InputHandler untuk callback
        self.input_handler = InputHandler(self.state, self.history, self)

        # Atur ukuran layar awal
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
        
        # Menggunakan state untuk menggambar grid
        draw_grid(self.screen, self.state)
        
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