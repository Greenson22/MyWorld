# src/input_handler.py (Versi Diperbarui)

import pygame
from ui import AnimalInfoBox
from config.game_config import CAMERA_SPEED
from world import spawn_animal_at # <-- Impor baru

class GameInputHandler:
    """Mengelola semua input game utama (di luar terminal)."""

    def __init__(self, game_instance):
        """Inisialisasi dengan referensi ke instance game utama."""
        self.game = game_instance
        self.camera = game_instance.camera
        self.terminal = game_instance.terminal
        self.animal_ui = game_instance.animal_selection_ui # <-- Referensi baru

    def process_events(self):
        """Memproses semua event diskrit (klik, tombol ditekan sekali) dari Pygame."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.running = False
                return

            if self.terminal.is_active:
                self.terminal.handle_event(self.terminal, event, self.game.world_map, self.game.animals, self.camera)
                continue
                
            # --- PENANGANAN EVENT UI SELEKSI HEWAN ---
            if self.animal_ui.handle_event(event):
                continue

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
        # --- LOGIKA SPAWN HEWAN BARU ---
        if event.button == 1:
            if self.animal_ui.selected_animal:
                self._spawn_animal_at_mouse(pygame.mouse.get_pos())
            else:
                self.game.info_box = None
                
        elif event.button == 3:
            self._handle_right_click(pygame.mouse.get_pos())
        elif event.button == 4:
            self.camera.zoom_in()
        elif event.button == 5:
            self.camera.zoom_out()

    def _handle_key_down(self, event):
        """Menangani event tombol keyboard ditekan."""
        if event.key == pygame.K_ESCAPE:
            if self.game.info_box:
                self.game.info_box = None
            elif self.animal_ui.selected_animal: # Batalkan seleksi hewan
                self.animal_ui.selected_animal = None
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
        for animal in reversed(self.game.animals):
            animal_rect = animal.get_screen_rect(self.camera)
            if animal_rect and animal_rect.collidepoint(mouse_pos):
                self.game.info_box = AnimalInfoBox(animal, self.game.info_font)
                break
                
    def _spawn_animal_at_mouse(self, mouse_pos):
        """Menelurkan hewan yang dipilih di posisi mouse."""
        species = self.animal_ui.selected_animal
        if not species: return

        world_x = int(self.camera.x + mouse_pos[0] / self.camera.tile_size)
        world_y = int(self.camera.y + mouse_pos[1] / self.camera.tile_size)
        
        # Panggil fungsi spawn yang sudah ada
        result = spawn_animal_at(self.game.world_map, self.game.animals, species, world_x, world_y)
        
        # (Opsional) Tampilkan hasil di terminal
        if "Error" in result:
             self.terminal.history.append(result)