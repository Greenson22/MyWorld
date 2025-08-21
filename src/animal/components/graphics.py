# src/animal/components/graphics.py
import pygame
import math
from config.animal_config import ANIMAL_SPECIES

class Graphics:
    def __init__(self, animal):
        self.animal = animal

    def draw(self, screen, camera, show_indicators=False):
        """Menggambar hewan dan indikatornya ke layar."""
        # Jangan gambar jika terlalu jauh atau di luar layar
        if camera.tile_size < 8 or not (camera.x <= self.animal.pixel_x < camera.x + camera.get_visible_tiles_x() and \
            camera.y <= self.animal.pixel_y < camera.y + camera.get_visible_tiles_y()):
            return

        sprite_list = ANIMAL_SPECIES[self.animal.species].get("sprites")
        if not sprite_list: return

        # Pilih frame sprite berdasarkan arah gerak
        original_sprite_grid = sprite_list[self.animal.current_frame]
        sprite_grid = [row[::-1] for row in original_sprite_grid] if self.animal.direction == 'right' else original_sprite_grid

        sprite_height, sprite_width = len(sprite_grid), len(sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5)*1.5
        sprite_render_width = sprite_width * pixel_size
        
        # Hitung posisi render di layar
        start_x = (self.animal.pixel_x - camera.x) * camera.tile_size + (camera.tile_size - sprite_render_width) / 2
        start_y = (self.animal.pixel_y - camera.y) * camera.tile_size + (camera.tile_size - sprite_height * pixel_size) / 2

        if show_indicators:
            self.draw_indicators(screen, camera, start_x, start_y, sprite_render_width)

        is_flashing_red = self.animal.is_hit and self.animal.hit_flash_timer % 8 < 4

        # Gambar setiap piksel dari sprite
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value > 0:
                    draw_color = (255, 20, 20) if is_flashing_red else self.animal.colors[pixel_value - 1]
                    pixel_x_pos = start_x + col_idx * pixel_size
                    pixel_y_pos = start_y + row_idx * pixel_size
                    rect = pygame.Rect(pixel_x_pos, pixel_y_pos, math.ceil(pixel_size), math.ceil(pixel_size))
                    pygame.draw.rect(screen, draw_color, rect)

    def draw_indicators(self, screen, camera, start_x, start_y, sprite_width):
        """Menggambar bar health dan lingkaran deteksi."""
        # Health Bar
        BAR_HEIGHT, BAR_PADDING = 4, 2
        health_bar_y = start_y - BAR_HEIGHT - BAR_PADDING
        health_ratio = self.animal.health / self.animal.max_health
        health_bar_width = int(health_ratio * sprite_width)
        pygame.draw.rect(screen, (50, 50, 50), (start_x, health_bar_y, sprite_width, BAR_HEIGHT))
        pygame.draw.rect(screen, (0, 255, 0), (start_x, health_bar_y, health_bar_width, BAR_HEIGHT))

        # Lingkaran Deteksi
        if self.animal.state == 'hunting': circle_color = (255, 0, 0)
        elif self.animal.state == 'fleeing': circle_color = (0, 0, 255)
        else: circle_color = (255, 255, 255)

        radius_in_pixels = self.animal.detection_radius * camera.tile_size
        center_x = (self.animal.pixel_x - camera.x) * camera.tile_size + camera.tile_size / 2
        center_y = (self.animal.pixel_y - camera.y) * camera.tile_size + camera.tile_size / 2
        pygame.draw.circle(screen, circle_color, (int(center_x), int(center_y)), int(radius_in_pixels), 1)

    def get_screen_rect(self, camera):
        """Mendapatkan persegi pembatas (bounding box) sprite di layar untuk deteksi klik."""
        sprite_list = ANIMAL_SPECIES[self.animal.species].get("sprites")
        if not sprite_list: return None

        original_sprite_grid = sprite_list[self.animal.current_frame]
        sprite_height, sprite_width = len(original_sprite_grid), len(original_sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5)

        sprite_render_width = sprite_width * pixel_size
        sprite_render_height = sprite_height * pixel_size
        
        start_x = (self.animal.pixel_x - camera.x) * camera.tile_size + (camera.tile_size - sprite_render_width) / 2
        start_y = (self.animal.pixel_y - camera.y) * camera.tile_size + (camera.tile_size - sprite_render_height) / 2

        return pygame.Rect(start_x, start_y, sprite_render_width, sprite_render_height)