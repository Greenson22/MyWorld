# src/animal/core.py
import random
from config.animal_config import ANIMAL_SPECIES
from .components.state import State
from .components.movement import Movement
from .components.combat import Combat
from .components.graphics import Graphics

class Animal:
    def __init__(self, x, y, species):
        # --- Atribut Utama ---
        self.x, self.y, self.species = x, y, species
        self.is_alive = True
        self.state = 'wandering'
        self.target_animal = None
        
        # --- Konfigurasi dari JSON ---
        species_config = ANIMAL_SPECIES[self.species]
        selected_palette = random.choice(species_config["palettes"])
        self.colors = selected_palette["colors"]
        self.outline_color = selected_palette["outline_color"]
        self.speed = species_config.get("speed", 0.04)
        self.wander_chance = species_config.get("wander_chance", 0.01)
        self.max_health = species_config.get("health", 100)
        self.health = self.max_health
        self.detection_radius = species_config.get("detection_radius", 5)
        self.attack_power = species_config.get("attack_power", 0)
        self.predators = species_config.get("predators", [])
        self.prey_list = species_config.get("prey", [])
        self.attack_cooldown_max = species_config.get("attack_cooldown", 60)
        self.action_cooldown = 0
        
        # --- Atribut Status & Posisi ---
        self.pixel_x, self.pixel_y = float(x), float(y)
        self.target_x, self.target_y = x, y
        self.is_moving = False
        
        # --- Atribut Animasi & Efek ---
        self.direction = 'right'
        self.current_frame, self.animation_speed, self.animation_timer = 0, 15, 0
        self.is_hit, self.hit_flash_timer, self.hit_flash_duration = False, 0, 20

        # --- Inisialisasi Komponen ---
        self.movement_handler = Movement(self)
        self.state_handler = State(self, self.movement_handler)
        self.combat_handler = Combat(self)
        self.graphics_handler = Graphics(self)

    def update(self, world_data, all_animals):
        """Update utama yang dipanggil setiap frame."""
        if not self.is_alive: return

        if self.is_hit:
            self.hit_flash_timer -= 1
            if self.hit_flash_timer <= 0: self.is_hit = False
            return

        if self.action_cooldown > 0: self.action_cooldown -= 1

        self.state_handler.update(world_data, all_animals)
        self.movement_handler.update()

    # --- Metode Pintasan ke Komponen ---
    def take_damage(self, amount, attacker):
        self.combat_handler.take_damage(amount, attacker)

    def draw(self, screen, camera, show_indicators=False):
        self.graphics_handler.draw(screen, camera, show_indicators)
        
    def get_screen_rect(self, camera):
        return self.graphics_handler.get_screen_rect(camera)

    def get_info(self):
        """Mengembalikan dictionary berisi informasi status hewan."""
        return {
            "species": self.species,
            "health": self.health,
            "max_health": self.max_health,
            "state": self.state
        }