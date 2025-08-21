# src/input_handler.py

import pygame
from ui import AnimalInfoBox
from config.game_config import CAMERA_SPEED

class GameInputHandler:
    """Mengelola semua input game utama (di luar terminal)."""

    def __init__(self, game_instance):
        """Inisialisasi dengan referensi ke instance game utama."""
        self.game = game_instance
        self.camera = game_instance.camera
        self.terminal = game_instance.terminal

    def process_events(self):
        """Memproses semua event diskrit (klik, tombol ditekan sekali) dari Pygame."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.running = False
                return

            # Jika terminal aktif, biarkan terminal yang menangani event
            if self.terminal.is_active:
                self.terminal.handle_event(self.terminal, event, self.game.world_map, self.game.animals, self.camera)
                continue

            # Jika terminal tidak aktif, proses event game
            if event.type == pygame.MOUSEBUTTONDOWN:
                self._handle_mouse_down(event)
            
            if event.type == pygame.KEYDOWN:
                self._handle_key_down(event)

    def process_continuous_input(self):
        """Memproses input kontinu (tombol ditahan) untuk pergerakan."""
        if self.terminal.is_active:
            return
            
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]: self.camera.move(-CAMERA_SPEED, 0)
        if keys[pygame.K_RIGHT]: self.camera.move(CAMERA_SPEED, 0)
        if keys[pygame.K_UP]: self.camera.move(0, -CAMERA_SPEED)
        if keys[pygame.K_DOWN]: self.camera.move(0, CAMERA_SPEED)
        
    def _handle_mouse_down(self, event):
        """Menangani event klik mouse."""
        if event.button == 1:  # Tombol kiri
            self.game.info_box = None
        elif event.button == 3:  # Tombol kanan
            self._handle_right_click(pygame.mouse.get_pos())
        elif event.button == 4:  # Scroll up
            self.camera.zoom_in()
        elif event.button == 5:  # Scroll down
            self.camera.zoom_out()

    def _handle_key_down(self, event):
        """Menangani event tombol keyboard ditekan."""
        if event.key == pygame.K_ESCAPE:
            if self.game.info_box:
                self.game.info_box = None
            else:
                self.game.running = False
        elif event.key == pygame.K_BACKQUOTE:
            self.terminal.toggle()
        elif event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
            self.camera.zoom_in()
        elif event.key == pygame.K_MINUS:
            self.camera.zoom_out()

    def _handle_right_click(self, mouse_pos):
        """Logika untuk menampilkan info box saat klik kanan."""
        self.game.info_box = None
        # Cek dari hewan yang paling atas (terakhir digambar)
        for animal in reversed(self.game.animals):
            animal_rect = animal.get_screen_rect(self.camera)
            if animal_rect and animal_rect.collidepoint(mouse_pos):
                # Buat info box baru dan berikan ke instance game
                self.game.info_box = AnimalInfoBox(animal, self.game.info_font)
                break