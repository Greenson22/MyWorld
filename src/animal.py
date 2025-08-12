# src/animal.py (Versi Diperbarui dengan Warna Unik)

import random
import pygame
import math
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT
from config.animal_config import ANIMAL_SPECIES

class Animal:
    def __init__(self, x, y, species):
        self.x = x
        self.y = y
        self.species = species
        
        species_config = ANIMAL_SPECIES[self.species]
        
        # --- BARU: Pilih palet warna acak saat hewan lahir ---
        selected_palette = random.choice(species_config["palettes"])
        self.colors = selected_palette["colors"]
        self.outline_color = selected_palette["outline_color"]
        # ----------------------------------------------------

        self.speed = species_config.get("speed", 0.04)
        self.wander_chance = species_config.get("wander_chance", 0.01)
        self.health = species_config.get("health", 100)
        self.diet = species_config.get("diet", "herbivore")

        self.pixel_x = float(x)
        self.pixel_y = float(y)

        self.target_x = x
        self.target_y = y
        self.is_moving = False

        self.current_frame = 0
        self.animation_speed = 15 
        self.animation_timer = 0
        
        self.direction = 'right'

    def update(self, world_data):
        if self.is_moving:
            self.animation_timer += 1
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                num_frames = len(ANIMAL_SPECIES[self.species]["sprites"])
                self.current_frame = (self.current_frame + 1) % num_frames
            
            dx = self.target_x - self.pixel_x
            dy = self.target_y - self.pixel_y
            distance = math.sqrt(dx**2 + dy**2)

            if distance < self.speed:
                self.pixel_x = float(self.target_x)
                self.pixel_y = float(self.target_y)
                self.x = self.target_x
                self.y = self.target_y
                self.is_moving = False
                self.current_frame = 0 
            else:
                self.pixel_x += (dx / distance) * self.speed
                self.pixel_y += (dy / distance) * self.speed
        else:
            if random.random() < self.wander_chance:
                self.find_new_target(world_data)

    def find_new_target(self, world_data):
        move_x = random.randint(-1, 1)
        move_y = random.randint(-1, 1)

        if move_x == 0 and move_y == 0:
            return

        if move_x > 0:
            self.direction = 'right'
        elif move_x < 0:
            self.direction = 'left'

        new_target_x = self.x + move_x
        new_target_y = self.y + move_y

        if 0 <= new_target_x < WORLD_WIDTH and 0 <= new_target_y < WORLD_HEIGHT:
            biome_type = world_data[new_target_x][new_target_y]
            if biome_type in [3, 4]:
                self.target_x = new_target_x
                self.target_y = new_target_y
                self.is_moving = True

    def draw(self, screen, camera):
        if camera.tile_size < 8:
            return

        if not (camera.x <= self.pixel_x < camera.x + camera.get_visible_tiles_x() and \
                camera.y <= self.pixel_y < camera.y + camera.get_visible_tiles_y()):
            return

        # --- DIUBAH: Gunakan warna instance, bukan dari config global ---
        colors = self.colors
        outline_color = self.outline_color
        # -----------------------------------------------------------------
        
        sprite_list = ANIMAL_SPECIES[self.species].get("sprites")
        if not sprite_list:
            return
            
        original_sprite_grid = sprite_list[self.current_frame]

        if self.direction == 'right':
            sprite_grid = [row[::-1] for row in original_sprite_grid]
        else:
            sprite_grid = original_sprite_grid
        
        sprite_height = len(sprite_grid)
        sprite_width = len(sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5)

        start_screen_x = (self.pixel_x - camera.x) * camera.tile_size + (camera.tile_size - sprite_width * pixel_size) / 2
        start_screen_y = (self.pixel_y - camera.y) * camera.tile_size + (camera.tile_size - sprite_height * pixel_size) / 2

        def draw_pixel(col_idx, row_idx, color):
            pixel_x = start_screen_x + col_idx * pixel_size
            pixel_y = start_screen_y + row_idx * pixel_size
            rect = pygame.Rect(pixel_x, pixel_y, pixel_size, pixel_size)
            pygame.draw.rect(screen, color, rect)
        
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value != 0:
                    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                        nx, ny = col_idx + dx, row_idx + dy
                        if not (0 <= nx < sprite_width and 0 <= ny < sprite_height and sprite_grid[ny][nx] != 0):
                            continue
                        
                        outline_x = start_screen_x + (col_idx + 0.5 + dx * 0.5) * pixel_size - pixel_size/2
                        outline_y = start_screen_y + (row_idx + 0.5 + dy * 0.5) * pixel_size - pixel_size/2
                        rect = pygame.Rect(outline_x, outline_y, pixel_size, pixel_size)
                        pygame.draw.rect(screen, outline_color, rect)

        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value > 0:
                    color_index = pixel_value - 1
                    if color_index < len(colors):
                        draw_pixel(col_idx, row_idx, colors[color_index])