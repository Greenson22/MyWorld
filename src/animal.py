# src/animal.py (Versi Diperbarui dengan Interaksi Predator-Mangsa)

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
        
        # --- Sifat dari Konfigurasi ---
        selected_palette = random.choice(species_config["palettes"])
        self.colors = selected_palette["colors"]
        self.outline_color = selected_palette["outline_color"]
        self.speed = species_config.get("speed", 0.04)
        self.wander_chance = species_config.get("wander_chance", 0.01)
        self.health = species_config.get("health", 100)
        self.detection_radius = species_config.get("detection_radius", 5)
        self.attack_power = species_config.get("attack_power", 0)
        self.predators = species_config.get("predators", [])
        self.prey_list = species_config.get("prey", [])
        self.attack_cooldown_max = species_config.get("attack_cooldown", 60)
        
        # --- Atribut Status ---
        self.is_alive = True
        self.state = 'wandering'  # 'wandering', 'hunting', 'fleeing'
        self.target_animal = None
        self.action_cooldown = 0

        # --- Atribut Gerak & Animasi ---
        self.pixel_x, self.pixel_y = float(x), float(y)
        self.target_x, self.target_y = x, y
        self.is_moving = False
        self.direction = 'right'
        self.current_frame = 0
        self.animation_speed = 15 
        self.animation_timer = 0

    def take_damage(self, amount):
        """Mengurangi health dan mengubah status jika mati."""
        self.health -= amount
        if self.health <= 0:
            self.health = 0
            self.is_alive = False

    def update(self, world_data, all_animals):
        """Update utama yang dipanggil setiap frame."""
        if not self.is_alive:
            return

        if self.action_cooldown > 0:
            self.action_cooldown -= 1

        self.run_state_logic(world_data, all_animals)
        self.move_and_animate()

    def run_state_logic(self, world_data, all_animals):
        """Menjalankan logika berdasarkan status hewan (berburu, kabur, dll)."""
        self.scan_for_animals(all_animals)

        if self.state == 'hunting':
            if self.target_animal and self.target_animal.is_alive:
                self.target_x = self.target_animal.x
                self.target_y = self.target_animal.y
                self.is_moving = True
                
                distance = math.sqrt((self.x - self.target_animal.x)**2 + (self.y - self.target_animal.y)**2)
                if distance < 1.5 and self.action_cooldown == 0:
                    self.target_animal.take_damage(self.attack_power)
                    self.action_cooldown = self.attack_cooldown_max
            else:
                self.state = 'wandering'
        
        elif self.state == 'fleeing':
            if self.target_animal and self.target_animal.is_alive:
                predator = self.target_animal
                flee_dx = self.x - predator.x
                flee_dy = self.y - predator.y
                dist = math.sqrt(flee_dx**2 + flee_dy**2)
                
                if dist > 0:
                    target_x = self.x + (flee_dx / dist) * 5
                    target_y = self.y + (flee_dy / dist) * 5
                    self.target_x = int(max(0, min(WORLD_WIDTH - 1, target_x)))
                    self.target_y = int(max(0, min(WORLD_HEIGHT - 1, target_y)))
                    self.is_moving = True
            else:
                self.state = 'wandering'

        elif self.state == 'wandering':
            if not self.is_moving and random.random() < self.wander_chance:
                self.find_new_wander_target(world_data)

    def scan_for_animals(self, all_animals):
        """Mencari hewan lain di sekitar (predator atau mangsa)."""
        if self.target_animal:
            dist = math.sqrt((self.x - self.target_animal.x)**2 + (self.y - self.target_animal.y)**2)
            if dist > self.detection_radius or not self.target_animal.is_alive:
                self.target_animal = None
                self.state = 'wandering'
        
        if self.state == 'wandering':
            for other in all_animals:
                if other is self or not other.is_alive:
                    continue
                
                distance = math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

                if distance <= self.detection_radius:
                    if other.species in self.predators:
                        self.state = 'fleeing'
                        self.target_animal = other
                        return
                    if self.prey_list and other.species in self.prey_list:
                        self.state = 'hunting'
                        self.target_animal = other
                        return

    def find_new_wander_target(self, world_data):
        """Mencari target acak di sekitar untuk dijelajahi."""
        move_x = random.randint(-1, 1)
        move_y = random.randint(-1, 1)
        if move_x == 0 and move_y == 0: return

        new_target_x = self.x + move_x
        new_target_y = self.y + move_y

        if 0 <= new_target_x < WORLD_WIDTH and 0 <= new_target_y < WORLD_HEIGHT:
            if world_data[new_target_x][new_target_y] in [3, 4, 5]:
                self.target_x, self.target_y = new_target_x, new_target_y
                self.is_moving = True

    def move_and_animate(self):
        """Mengatur pergerakan pixel-per-pixel dan animasi sprite."""
        if not self.is_moving:
            self.current_frame = 0
            return

        dx = self.target_x - self.pixel_x
        dy = self.target_y - self.pixel_y
        
        if dx > 0: self.direction = 'right'
        elif dx < 0: self.direction = 'left'

        distance = math.sqrt(dx**2 + dy**2)
        
        self.animation_timer += 1
        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0
            num_frames = len(ANIMAL_SPECIES[self.species]["sprites"])
            self.current_frame = (self.current_frame + 1) % num_frames

        if distance < self.speed:
            self.pixel_x, self.pixel_y = float(self.target_x), float(self.target_y)
            self.x, self.y = self.target_x, self.target_y
            self.is_moving = False
            self.current_frame = 0
        else:
            self.pixel_x += (dx / distance) * self.speed
            self.pixel_y += (dy / distance) * self.speed
    
    def draw(self, screen, camera):
        """Menggambar hewan ke layar."""
        if camera.tile_size < 8: return

        if not (camera.x <= self.pixel_x < camera.x + camera.get_visible_tiles_x() and \
                camera.y <= self.pixel_y < camera.y + camera.get_visible_tiles_y()):
            return

        colors, outline_color = self.colors, self.outline_color
        sprite_list = ANIMAL_SPECIES[self.species].get("sprites")
        if not sprite_list: return
            
        original_sprite_grid = sprite_list[self.current_frame]
        sprite_grid = [row[::-1] for row in original_sprite_grid] if self.direction == 'right' else original_sprite_grid
        
        sprite_height, sprite_width = len(sprite_grid), len(sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5)
        start_screen_x = (self.pixel_x - camera.x) * camera.tile_size + (camera.tile_size - sprite_width * pixel_size) / 2
        start_screen_y = (self.pixel_y - camera.y) * camera.tile_size + (camera.tile_size - sprite_height * pixel_size) / 2

        # (Logika menggambar outline dan tubuh hewan tidak berubah)
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value > 0:
                    color_index = pixel_value - 1
                    if color_index < len(colors):
                        pixel_x = start_screen_x + col_idx * pixel_size
                        pixel_y = start_screen_y + row_idx * pixel_size
                        rect = pygame.Rect(pixel_x, pixel_y, pixel_size, pixel_size)
                        pygame.draw.rect(screen, colors[color_index], rect)