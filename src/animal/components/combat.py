# src/animal/components/combat.py
import math
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT

class Combat:
    def __init__(self, animal):
        self.animal = animal
        self.knockback_strength = 0.8

    def take_damage(self, amount, attacker):
        """Mengelola saat hewan menerima kerusakan."""
        if not self.animal.is_alive:
            return
            
        self.animal.health -= amount
        self.animal.is_hit = True
        self.animal.hit_flash_timer = self.animal.hit_flash_duration
        self.animal.is_moving = False
        
        self.apply_knockback(attacker)
        
        if self.animal.health <= 0:
            self.animal.health = 0
            self.animal.is_alive = False

    def apply_knockback(self, attacker):
        """Menerapkan efek terpental saat diserang."""
        dx = self.animal.pixel_x - attacker.pixel_x
        dy = self.animal.pixel_y - attacker.pixel_y
        dist = math.sqrt(dx**2 + dy**2)
        
        if dist > 0:
            knock_x = self.animal.pixel_x + (dx / dist) * self.knockback_strength
            knock_y = self.animal.pixel_y + (dy / dist) * self.knockback_strength
            
            self.animal.pixel_x = max(0, min(WORLD_WIDTH - 1, knock_x))
            self.animal.pixel_y = max(0, min(WORLD_HEIGHT - 1, knock_y))
            self.animal.x = int(self.animal.pixel_x)
            self.animal.y = int(self.animal.pixel_y)