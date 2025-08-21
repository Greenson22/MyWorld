# src/animal.py (Versi Diperbarui dengan Gambar Indikator)

import random
import pygame
import math
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT
from config.animal_config import ANIMAL_SPECIES

class Animal:
    def __init__(self, x, y, species):
        # ... (kode __init__ tidak berubah) ...
        self.x, self.y, self.species = x, y, species
        species_config = ANIMAL_SPECIES[self.species]

        selected_palette = random.choice(species_config["palettes"])
        self.colors, self.outline_color = selected_palette["colors"], selected_palette["outline_color"]
        self.speed = species_config.get("speed", 0.04)
        self.wander_chance = species_config.get("wander_chance", 0.01)
        
        self.max_health = species_config.get("health", 100)
        self.health = self.max_health
        
        self.detection_radius = species_config.get("detection_radius", 5)
        self.attack_power = species_config.get("attack_power", 0)
        self.predators = species_config.get("predators", [])
        self.prey_list = species_config.get("prey", [])
        self.attack_cooldown_max = species_config.get("attack_cooldown", 60)
        
        self.max_stamina = species_config.get("max_stamina", 100)
        self.stamina = self.max_stamina
        self.stamina_recovery_rate = species_config.get("stamina_recovery_rate", 0.5)
        self.is_exhausted = False

        self.is_alive = True
        self.state = 'wandering'
        self.target_animal = None
        self.action_cooldown = 0
        
        self.is_hit, self.hit_flash_timer, self.hit_flash_duration = False, 0, 20
        self.knockback_strength = 0.8

        self.pixel_x, self.pixel_y = float(x), float(y)
        self.target_x, self.target_y = x, y
        self.is_moving = False
        self.direction = 'right'
        self.current_frame, self.animation_speed, self.animation_timer = 0, 15, 0

    # ... (metode take_damage hingga move_and_animate tidak berubah) ...
    def take_damage(self, amount, attacker):
        if not self.is_alive: return
        self.health -= amount
        self.is_hit, self.hit_flash_timer, self.is_moving = True, self.hit_flash_duration, False
        self.apply_knockback(attacker)
        if self.health <= 0:
            self.health, self.is_alive = 0, False

    def apply_knockback(self, attacker):
        dx, dy = self.pixel_x - attacker.pixel_x, self.pixel_y - attacker.pixel_y
        dist = math.sqrt(dx**2 + dy**2)
        if dist > 0:
            knock_x = self.pixel_x + (dx / dist) * self.knockback_strength
            knock_y = self.pixel_y + (dy / dist) * self.knockback_strength
            self.pixel_x = max(0, min(WORLD_WIDTH - 1, knock_x))
            self.pixel_y = max(0, min(WORLD_HEIGHT - 1, knock_y))
            self.x, self.y = int(self.pixel_x), int(self.pixel_y)

    def update(self, world_data, all_animals):
        if not self.is_alive: return

        if self.is_hit:
            self.hit_flash_timer -= 1
            if self.hit_flash_timer <= 0: self.is_hit = False
            return
        
        if self.action_cooldown > 0: self.action_cooldown -= 1

        self.manage_stamina()
        self.run_state_logic(world_data, all_animals)
        self.move_and_animate()

    def manage_stamina(self):
        running_states = ['hunting', 'fleeing']
        
        if self.state in running_states and self.is_moving:
            self.stamina -= 1
        elif not self.is_moving:
            self.stamina = min(self.max_stamina, self.stamina + self.stamina_recovery_rate)

        if self.stamina <= 0:
            self.is_exhausted = True
            self.state = 'resting'
        
        if self.is_exhausted and self.stamina > self.max_stamina / 2:
            self.is_exhausted = False

    def run_state_logic(self, world_data, all_animals):
        if self.state == 'resting':
            self.is_moving = False
            if not self.is_exhausted:
                self.state = 'wandering'
            return

        self.scan_for_animals(all_animals)

        if self.state == 'hunting':
            if self.target_animal and self.target_animal.is_alive:
                self.target_x, self.target_y = self.target_animal.x, self.target_animal.y
                self.is_moving = True
                distance = math.sqrt((self.pixel_x - self.target_animal.pixel_x)**2 + (self.pixel_y - self.target_animal.pixel_y)**2)
                if distance < 1.5 and self.action_cooldown == 0:
                    self.target_animal.take_damage(self.attack_power, self)
                    self.action_cooldown, self.is_moving = self.attack_cooldown_max, False
            else:
                self.state = 'wandering'
        
        elif self.state == 'fleeing':
            if self.target_animal and self.target_animal.is_alive:
                predator = self.target_animal
                flee_dx, flee_dy = self.x - predator.x, self.y - predator.y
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
        if self.is_exhausted: return
        
        if self.target_animal and (not self.target_animal.is_alive or \
            math.sqrt((self.pixel_x - self.target_animal.pixel_x)**2 + (self.pixel_y - self.target_animal.pixel_y)**2) > self.detection_radius):
            self.target_animal, self.state = None, 'wandering'
        
        if self.state == 'wandering':
            for other in all_animals:
                if other is self or not other.is_alive: continue
                distance = math.sqrt((self.pixel_x - other.pixel_x)**2 + (self.pixel_y - other.pixel_y)**2)
                if distance <= self.detection_radius:
                    if other.species in self.predators:
                        self.state = 'fleeing'; self.target_animal = other; return
                    if self.prey_list and other.species in self.prey_list:
                        self.state = 'hunting'; self.target_animal = other; return

    def find_new_wander_target(self, world_data):
        move_x, move_y = random.randint(-1, 1), random.randint(-1, 1)
        if move_x == 0 and move_y == 0: return
        new_target_x, new_target_y = self.x + move_x, self.y + move_y
        if 0 <= new_target_x < WORLD_WIDTH and 0 <= new_target_y < WORLD_HEIGHT and \
           world_data[new_target_x][new_target_y] in [3, 4, 5]:
            self.target_x, self.target_y = new_target_x, new_target_y
            self.is_moving = True

    def move_and_animate(self):
        if not self.is_moving:
            self.current_frame = 0; return

        dx, dy = self.target_x - self.pixel_x, self.target_y - self.pixel_y
        if dx > 0: self.direction = 'right'
        elif dx < 0: self.direction = 'left'

        distance = math.sqrt(dx**2 + dy**2)
        if distance > 0:
            self.animation_timer += 1
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                num_frames = len(ANIMAL_SPECIES[self.species]["sprites"])
                self.current_frame = (self.current_frame + 1) % num_frames

            if distance < self.speed:
                self.pixel_x, self.pixel_y = float(self.target_x), float(self.target_y)
                self.x, self.y = self.target_x, self.y
                self.is_moving = False; self.current_frame = 0
            else:
                self.pixel_x += (dx / distance) * self.speed
                self.pixel_y += (dy / distance) * self.speed
    
    # --- BARU: Metode untuk mendapatkan info hewan ---
    def get_info(self):
        """Mengembalikan dictionary berisi informasi status hewan."""
        return {
            "species": self.species,
            "health": self.health,
            "max_health": self.max_health,
            "stamina": self.stamina,
            "max_stamina": self.max_stamina,
            "state": self.state
        }

    # --- BARU: Metode untuk mendapatkan bounding box di layar ---
    def get_screen_rect(self, camera):
        """Mendapatkan persegi pembatas (bounding box) sprite di layar."""
        sprite_list = ANIMAL_SPECIES[self.species].get("sprites")
        if not sprite_list: return None

        original_sprite_grid = sprite_list[self.current_frame]
        
        sprite_height, sprite_width = len(original_sprite_grid), len(original_sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5)

        sprite_render_width = sprite_width * pixel_size
        sprite_render_height = sprite_height * pixel_size

        start_x = (self.pixel_x - camera.x) * camera.tile_size + (camera.tile_size - sprite_render_width) / 2
        start_y = (self.pixel_y - camera.y) * camera.tile_size + (camera.tile_size - sprite_render_height) / 2

        return pygame.Rect(start_x, start_y, sprite_render_width, sprite_render_height)

    def draw_indicators(self, screen, camera, start_x, start_y, sprite_width):
        # ... (kode draw_indicators tidak berubah) ...
        BAR_HEIGHT = 4
        BAR_PADDING = 2
        
        health_bar_y = start_y - BAR_HEIGHT - BAR_PADDING
        
        health_ratio = self.health / self.max_health
        health_bar_width = int(health_ratio * sprite_width)
        pygame.draw.rect(screen, (50, 50, 50), (start_x, health_bar_y, sprite_width, BAR_HEIGHT))
        pygame.draw.rect(screen, (0, 255, 0), (start_x, health_bar_y, health_bar_width, BAR_HEIGHT))

        stamina_bar_y = health_bar_y - BAR_HEIGHT - BAR_PADDING

        stamina_ratio = self.stamina / self.max_stamina
        stamina_bar_width = int(stamina_ratio * sprite_width)
        pygame.draw.rect(screen, (50, 50, 50), (start_x, stamina_bar_y, sprite_width, BAR_HEIGHT))
        pygame.draw.rect(screen, (255, 255, 0), (start_x, stamina_bar_y, stamina_bar_width, BAR_HEIGHT))

    def draw(self, screen, camera, show_indicators=False):
        # ... (kode draw tidak berubah) ...
        if camera.tile_size < 8 or not (camera.x <= self.pixel_x < camera.x + camera.get_visible_tiles_x() and \
            camera.y <= self.pixel_y < camera.y + camera.get_visible_tiles_y()):
            return

        sprite_list = ANIMAL_SPECIES[self.species].get("sprites")
        if not sprite_list: return
            
        original_sprite_grid = sprite_list[self.current_frame]
        sprite_grid = [row[::-1] for row in original_sprite_grid] if self.direction == 'right' else original_sprite_grid
        
        sprite_height, sprite_width = len(sprite_grid), len(sprite_grid[0])
        pixel_size = camera.tile_size / max(sprite_width, sprite_height, 5)
        
        sprite_render_width = sprite_width * pixel_size
        start_x = (self.pixel_x - camera.x) * camera.tile_size + (camera.tile_size - sprite_render_width) / 2
        start_y = (self.pixel_y - camera.y) * camera.tile_size + (camera.tile_size - sprite_height * pixel_size) / 2

        if show_indicators:
            self.draw_indicators(screen, camera, start_x, start_y, sprite_render_width)

        is_flashing_red = self.is_hit and self.hit_flash_timer % 8 < 4
        
        for row_idx, row in enumerate(sprite_grid):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value > 0:
                    draw_color = (255, 20, 20) if is_flashing_red else self.colors[pixel_value - 1]
                    pixel_x_pos = start_x + col_idx * pixel_size
                    pixel_y_pos = start_y + row_idx * pixel_size
                    rect = pygame.Rect(pixel_x_pos, pixel_y_pos, math.ceil(pixel_size), math.ceil(pixel_size))
                    pygame.draw.rect(screen, draw_color, rect)