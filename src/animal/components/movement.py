# src/animal/components/movement.py
import random
import math
from config.game_config import WORLD_WIDTH, WORLD_HEIGHT
from config import ANIMAL_SPECIES

class Movement:
    def __init__(self, animal):
        self.animal = animal

    def update(self):
        """Mengelola pergerakan dan animasi setiap frame."""
        if not self.animal.is_moving:
            self.animal.current_frame = 0
            return

        dx = self.animal.target_x - self.animal.pixel_x
        dy = self.animal.target_y - self.animal.pixel_y
        
        if dx > 0: self.animal.direction = 'left'
        elif dx < 0: self.animal.direction = 'right'

        distance = math.sqrt(dx**2 + dy**2)
        if distance > 0:
            # Update animasi
            self.animal.animation_timer += 1
            if self.animal.animation_timer >= self.animal.animation_speed:
                self.animal.animation_timer = 0
                num_frames = len(ANIMAL_SPECIES[self.animal.species]["sprites"])
                self.animal.current_frame = (self.animal.current_frame + 1) % num_frames

            # Update posisi
            # Hentikan hewan (selain yang berburu) jika sudah sangat dekat dengan pusat tile tujuan.
            # Hewan yang berburu dikendalikan oleh state handler-nya (akan berhenti saat menyerang).
            if distance < self.animal.speed and self.animal.state != 'hunting':
                self.animal.pixel_x = float(self.animal.target_x)
                self.animal.pixel_y = float(self.animal.target_y)
                self.animal.is_moving = False
                self.animal.current_frame = 0
            else:
                # Jika tidak, terus bergerak menuju target.
                self.animal.pixel_x += (dx / distance) * self.animal.speed
                self.animal.pixel_y += (dy / distance) * self.animal.speed

        # Selalu perbarui posisi grid (x, y) dari posisi piksel yang tepat setiap frame.
        # Ini penting agar hewan lain menargetkan lokasi yang benar.
        self.animal.x = int(self.animal.pixel_x)
        self.animal.y = int(self.animal.pixel_y)

    def find_new_wander_target(self, world_data):
        """Mencari tujuan baru saat dalam mode 'wandering'."""
        move_x, move_y = random.randint(-1, 1), random.randint(-1, 1)
        if move_x == 0 and move_y == 0: return
        
        new_target_x = self.animal.x + move_x
        new_target_y = self.animal.y + move_y
        
        if 0 <= new_target_x < WORLD_WIDTH and 0 <= new_target_y < WORLD_HEIGHT and \
           world_data[new_target_x][new_target_y] in [3, 4, 5]: # Cek bioma yang bisa dihuni
            self.animal.target_x = new_target_x
            self.animal.target_y = new_target_y
            self.animal.is_moving = True