# src/game.py (Versi yang Diperbarui)

import pygame
from config.game_config import SCREEN_WIDTH, SCREEN_HEIGHT, WORLD_WIDTH, WORLD_HEIGHT
from world import generate_world, spawn_animal_at
from ui import draw_world, draw_ui, AnimalSelectionUI # <-- Impor baru
from camera import Camera
from terminal import Terminal
from input_handler import GameInputHandler

class Game:
    """Mengenkapsulasi semua logika dan state dari simulasi."""

    def __init__(self):
        """Inisialisasi Pygame, jendela, dan semua komponen game."""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Simulasi Dunia | Tekan '~' untuk membuka terminal")
        self.clock = pygame.time.Clock()
        self.info_font = pygame.font.SysFont(None, 24)

        self.world_map = generate_world()
        self.animals = []
        self.camera = Camera(WORLD_WIDTH, WORLD_HEIGHT)
        self.terminal = Terminal(self.info_font, {"show_indicators": False})
        
        # --- UI BARU ---
        self.animal_selection_ui = AnimalSelectionUI(self.info_font)
        
        self.input_handler = GameInputHandler(self)
        
        self.info_box = None
        self.running = True

    def run(self):
        """Loop utama permainan."""
        while self.running:
            self.input_handler.process_events()
            self._update_state()
            self._render()
            
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()

    def _update_state(self):
        """Memperbarui status semua objek di dalam game."""
        self.input_handler.process_continuous_input()
            
        for animal in self.animals:
            animal.update(self.world_map, self.animals)
        
        self.animals = [animal for animal in self.animals if animal.is_alive]
        
        if self.info_box and not self.info_box.animal.is_alive:
            self.info_box = None

    def _render(self):
        """Menggambar semua elemen ke layar."""
        self.screen.fill((0, 0, 0))
        
        draw_world(self.screen, self.world_map, self.camera)
        
        for animal in self.animals:
            show_indicators = self.terminal.game_settings["show_indicators"]
            animal.draw(self.screen, self.camera, show_indicators)

        draw_ui(self.screen, self.camera, self.info_font)
        
        # --- GAMBAR UI BARU ---
        self.animal_selection_ui.draw(self.screen)
        self.animal_selection_ui.draw_cursor_preview(self.screen, self.camera)
        
        self.terminal.draw(self.terminal, self.screen)
        
        if self.info_box:
            self.info_box.draw(self.screen)