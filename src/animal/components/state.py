# src/animal/components/state.py
import random
import math
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT

class State:
    def __init__(self, animal, movement_component):
        self.animal = animal
        self.movement = movement_component

    def update(self, world_data, all_animals):
        """Menjalankan logika status hewan (berburu, kabur, dll.)."""
        self.scan_for_animals(all_animals)

        if self.animal.state == 'hunting':
            self.handle_hunting_state()
        elif self.animal.state == 'fleeing':
            self.handle_fleeing_state()
        elif self.animal.state == 'wandering':
            self.handle_wandering_state(world_data)

    def scan_for_animals(self, all_animals):
        """Memindai hewan lain di sekitar untuk mangsa atau predator."""
        # Reset target jika sudah mati atau terlalu jauh
        if self.animal.target_animal and (not self.animal.target_animal.is_alive or \
            math.sqrt((self.animal.pixel_x - self.animal.target_animal.pixel_x)**2 + (self.animal.pixel_y - self.animal.target_animal.pixel_y)**2) > self.animal.detection_radius):
            self.animal.target_animal = None
            self.animal.state = 'wandering'

        # Jika sedang idle, cari target baru
        if self.animal.state == 'wandering':
            for other in all_animals:
                if other is self.animal or not other.is_alive: continue
                distance = math.sqrt((self.animal.pixel_x - other.pixel_x)**2 + (self.animal.pixel_y - other.pixel_y)**2)
                
                if distance <= self.animal.detection_radius:
                    if other.species in self.animal.predators:
                        self.animal.state = 'fleeing'
                        self.animal.target_animal = other
                        return
                    if self.animal.prey_list and other.species in self.animal.prey_list:
                        self.animal.state = 'hunting'
                        self.animal.target_animal = other
                        return

    def handle_hunting_state(self):
        """Logika saat hewan sedang berburu."""
        if self.animal.target_animal and self.animal.target_animal.is_alive:
            self.animal.target_x, self.animal.target_y = self.animal.target_animal.x, self.animal.target_animal.y
            self.animal.is_moving = True
            distance = math.sqrt((self.animal.pixel_x - self.animal.target_animal.pixel_x)**2 + (self.animal.pixel_y - self.animal.target_animal.pixel_y)**2)
            
            # Jika cukup dekat, serang
            if distance < 1.5 and self.animal.action_cooldown == 0:
                self.animal.target_animal.take_damage(self.animal.attack_power, self.animal)
                self.animal.action_cooldown = self.animal.attack_cooldown_max
                # --- PERBAIKAN ---
                # Hapus baris 'self.animal.is_moving = False' agar predator tetap mengejar
        else:
            self.animal.state = 'wandering'

    def handle_fleeing_state(self):
        """Logika saat hewan sedang kabur dari predator."""
        if self.animal.target_animal and self.animal.target_animal.is_alive:
            predator = self.animal.target_animal
            flee_dx, flee_dy = self.animal.x - predator.x, self.animal.y - predator.y
            dist = math.sqrt(flee_dx**2 + flee_dy**2)
            
            if dist > 0:
                target_x = self.animal.x + (flee_dx / dist) * 5
                target_y = self.animal.y + (flee_dy / dist) * 5
                self.animal.target_x = int(max(0, min(WORLD_WIDTH - 1, target_x)))
                self.animal.target_y = int(max(0, min(WORLD_HEIGHT - 1, target_y)))
                self.animal.is_moving = True
        else:
            self.animal.state = 'wandering'

    def handle_wandering_state(self, world_data):
        """Logika saat hewan sedang berkelana tanpa tujuan."""
        if not self.animal.is_moving and random.random() < self.animal.wander_chance:
            self.movement.find_new_wander_target(world_data)