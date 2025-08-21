# src/game.py

import pygame
from config.game_config import SCREEN_WIDTH, SCREEN_HEIGHT, CAMERA_SPEED, WORLD_WIDTH, WORLD_HEIGHT
from world import generate_world
from ui import draw_world, draw_ui, AnimalInfoBox
from camera import Camera
from terminal import Terminal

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
        
        self.game_settings = {
            "show_indicators": False 
        }
        
        self.terminal = Terminal(self.info_font, self.game_settings)
        self.info_box = None
        self.running = True

    def run(self):
        """Loop utama permainan."""
        while self.running:
            self._handle_events()
            self._update_state()
            self._render()
            
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

    def _handle_events(self):
        """Memproses semua input dari pengguna."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if self.terminal.is_active:
                self.terminal.handle_event(self.terminal, event, self.world_map, self.animals, self.camera)
            else:
                self._handle_game_events(event)

    def _handle_game_events(self, event):
        """Memproses input saat terminal tidak aktif."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:  # Tombol kanan mouse
                self._handle_right_click(pygame.mouse.get_pos())
            elif event.button == 1: # Tombol kiri mouse
                self.info_box = None
            elif event.button == 4: self.camera.zoom_in()
            elif event.button == 5: self.camera.zoom_out()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.info_box:
                    self.info_box = None
                else:
                    self.running = False
            if event.key == pygame.K_BACKQUOTE: self.terminal.toggle()
            if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS: self.camera.zoom_in()
            if event.key == pygame.K_MINUS: self.camera.zoom_out()

    def _handle_right_click(self, mouse_pos):
        """Logika saat mouse kanan diklik untuk menampilkan info hewan."""
        self.info_box = None
        for animal in reversed(self.animals):
            animal_rect = animal.get_screen_rect(self.camera)
            if animal_rect and animal_rect.collidepoint(mouse_pos):
                self.info_box = AnimalInfoBox(animal, self.info_font)
                break

    def _update_state(self):
        """Memperbarui status semua objek di dalam game."""
        if not self.terminal.is_active:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]: self.camera.move(-CAMERA_SPEED, 0)
            if keys[pygame.K_RIGHT]: self.camera.move(CAMERA_SPEED, 0)
            if keys[pygame.K_UP]: self.camera.move(0, -CAMERA_SPEED)
            if keys[pygame.K_DOWN]: self.camera.move(0, CAMERA_SPEED)
            
        for animal in self.animals:
            animal.update(self.world_map, self.animals)
        
        # Hapus hewan yang sudah mati dari daftar
        self.animals = [animal for animal in self.animals if animal.is_alive]
        
        # Tutup info box jika hewannya mati
        if self.info_box and not self.info_box.animal.is_alive:
            self.info_box = None

    def _render(self):
        """Menggambar semua elemen ke layar."""
        self.screen.fill((0, 0, 0))
        
        draw_world(self.screen, self.world_map, self.camera)
        
        for animal in self.animals:
            animal.draw(self.screen, self.camera, self.game_settings["show_indicators"])

        draw_ui(self.screen, self.camera, self.info_font)
        
        self.terminal.draw(self.terminal, self.screen)
        
        if self.info_box:
            self.info_box.draw(self.screen)