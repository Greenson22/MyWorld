# src/ui/animal_selection_ui.py (Versi Final)

import pygame
from config import ANIMAL_SPECIES
from config.game_config import SCREEN_WIDTH, SCREEN_HEIGHT

class AnimalSelectionUI:
    """
    UI horizontal di bagian bawah untuk memilih hewan yang akan ditelurkan.
    """
    def __init__(self, font):
        self.font = font
        self.is_visible = True
        
        panel_height = 80 # Sedikit lebih tinggi untuk ruang
        panel_width = 400
        panel_x = (SCREEN_WIDTH - panel_width) / 2
        panel_y = SCREEN_HEIGHT - panel_height - 10
        self.panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        
        self.buttons = {}
        self.selected_animal = None

        self.BG_COLOR = (0, 0, 0, 150)
        self.BORDER_COLOR = (255, 255, 255)
        self.TEXT_COLOR = (255, 255, 255)
        self.HIGHLIGHT_COLOR = (100, 100, 100, 200)
        
        self._create_buttons()

    def _create_buttons(self):
        """Membuat tombol untuk setiap spesies hewan secara horizontal."""
        num_animals = len(ANIMAL_SPECIES)
        # Beri ruang lebih banyak untuk setiap tombol
        button_width = (self.panel_rect.width - 10 * (num_animals + 1)) / num_animals
        button_height = self.panel_rect.height - 20
        start_x = self.panel_rect.x + 10
        
        for i, species_name in enumerate(ANIMAL_SPECIES.keys()):
            button_x = start_x + i * (button_width + 10)
            button_rect = pygame.Rect(button_x, self.panel_rect.y + 10, button_width, button_height)
            self.buttons[species_name] = button_rect
            
    def handle_event(self, event):
        """Menangani input klik mouse untuk memilih hewan."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_visible and self.panel_rect.collidepoint(event.pos):
                for species, rect in self.buttons.items():
                    if rect.collidepoint(event.pos):
                        self.selected_animal = species if self.selected_animal != species else None
                        return True
        return False

    def draw(self, screen):
        """Menggambar panel pemilihan hewan."""
        if not self.is_visible:
            return

        panel_surface = pygame.Surface(self.panel_rect.size, pygame.SRCALPHA)
        panel_surface.fill(self.BG_COLOR)
        pygame.draw.rect(panel_surface, self.BORDER_COLOR, panel_surface.get_rect(), 1)

        for species, rect in self.buttons.items():
            local_rect = rect.move(-self.panel_rect.x, -self.panel_rect.y)
            
            if self.selected_animal == species:
                pygame.draw.rect(panel_surface, self.HIGHLIGHT_COLOR, local_rect)
            
            # --- PERUBAHAN POSISI & URUTAN GAMBAR ---
            # 1. Gambar sprite terlebih dahulu agar berada di atas
            self._draw_animal_sprite(panel_surface, species, local_rect)

            # 2. Gambar teks di bawah sprite
            text_surf = self.font.render(species.capitalize(), True, self.TEXT_COLOR)
            # Atur posisi teks di bagian bawah tombol
            text_rect = text_surf.get_rect(center=(local_rect.centerx, local_rect.bottom - 15))
            panel_surface.blit(text_surf, text_rect)


        screen.blit(panel_surface, self.panel_rect.topleft)

    def _draw_animal_sprite(self, surface, species, rect):
        """Menggambar sprite kecil hewan di dalam tombol."""
        sprite_grid = ANIMAL_SPECIES[species]['sprites'][0]
        palette = ANIMAL_SPECIES[species]['palettes'][0]['colors']
        
        # --- PERUBAHAN UKURAN SPRITE ---
        pixel_size = 4.0 # Sprite lebih besar
        
        sprite_render_width = len(sprite_grid[0]) * pixel_size
        
        # Atur posisi sprite di bagian atas-tengah tombol
        start_x = rect.x + (rect.width - sprite_render_width) / 2
        start_y = rect.y + 5

        for row_idx, row in enumerate(sprite_grid):
            for col_idx, val in enumerate(row):
                if val > 0:
                    color = palette[val - 1]
                    pygame.draw.rect(surface, color, (start_x + col_idx * pixel_size, start_y + row_idx * pixel_size, pixel_size, pixel_size))

    def draw_cursor_preview(self, screen, camera):
        """Menggambar preview hewan di kursor jika ada yang terpilih."""
        if self.selected_animal:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            
            sprite_grid = ANIMAL_SPECIES[self.selected_animal]['sprites'][0]
            palette = ANIMAL_SPECIES[self.selected_animal]['palettes'][0]['colors']

            pixel_size = camera.tile_size / 5
            for row_idx, row in enumerate(sprite_grid):
                for col_idx, val in enumerate(row):
                    if val > 0:
                        color = palette[val-1]
                        pygame.draw.rect(screen, color, (mouse_x + col_idx * pixel_size, mouse_y + row_idx * pixel_size, pixel_size, pixel_size))