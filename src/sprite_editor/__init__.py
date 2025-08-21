# src/sprite_editor/__init__.py

import pygame
from .config import SCREEN_WIDTH, SCREEN_HEIGHT, FONT_SIZE, BLACK
from .state import EditorState
from .file_handler import load_sprite
from .history_handler import HistoryHandler
from .input_handler import InputHandler
from .ui import draw_grid, draw_ui_panel, draw_selection_rect

class SpriteEditor:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Sprite Editor Hewan")
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.clock = pygame.time.Clock()

        self.state = EditorState()
        self.history = HistoryHandler()
        self.input_handler = InputHandler(self.state, self.history)

        load_sprite(self.state, self.history)

    def run(self):
        running = True
        while running:
            running = self.input_handler.handle_events()
            self.draw()
            self.clock.tick(60)
        pygame.quit()

    def draw(self):
        # --- PERBAIKAN: Tambahkan baris ini untuk membersihkan layar ---
        self.screen.fill(BLACK) 
        
        draw_grid(self.screen, self.state.grid_data, self.state.current_palette, self.state.background_color)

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