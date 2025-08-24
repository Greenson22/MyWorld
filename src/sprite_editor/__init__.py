# src/sprite_editor/__init__.py

import pygame
from .config import (
    CELL_SIZE,
    TOOLBAR_HEIGHT,
    SIDEBAR_WIDTH,
    STATUS_BAR_HEIGHT,
    DARK_THEME_BG,
    FONT_SIZE
)
from .state import EditorState
from .file_handler import load_data
from .history_handler import HistoryHandler
from .input_handler import InputHandler
from .ui import (
    draw_grid,
    draw_ui,
    draw_selection_rect
)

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
        self.status_message = ""
        self.status_timer = 0

    def update_screen_size(self):
        """Perbarui ukuran jendela berdasarkan ukuran grid saat ini."""
        width = self.state.grid_width * CELL_SIZE + SIDEBAR_WIDTH
        height = self.state.grid_height * CELL_SIZE + TOOLBAR_HEIGHT + STATUS_BAR_HEIGHT
        self.screen = pygame.display.set_mode((width, height))
        
    def set_status_message(self, message, duration=3000):
        self.status_message = message
        self.status_timer = pygame.time.get_ticks() + duration

    def run(self):
        running = True
        while running:
            running = self.input_handler.handle_events()
            
            self.update()
            self.draw()
            self.clock.tick(60)
        pygame.quit()

    def update(self):
        if self.status_timer > 0 and pygame.time.get_ticks() > self.status_timer:
            self.status_message = ""
            self.status_timer = 0
            
    def draw(self):
        self.screen.fill(DARK_THEME_BG) 
        
        # Gambar grid, area seleksi, dan semua elemen UI
        draw_grid(self.screen, self.state, self.font)
        if self.state.selection_start and self.state.selection_end:
            draw_selection_rect(self.screen, self.state)
            
        draw_ui(self.screen, self.state, self.font, self.status_message)
        
        if self.state.color_picker:
            self.state.color_picker.draw(self.screen)
            
        pygame.display.flip()

def run_editor():
    """Fungsi utama untuk membuat instance dan menjalankan editor."""
    editor = SpriteEditor()
    editor.run()