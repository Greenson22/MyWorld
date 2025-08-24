# src/camera.py (Versi Diperbarui)

import pygame
# DIUBAH: Impor dari file konfigurasi yang benar di bagian atas
from config.game_config import SCREEN_WIDTH, SCREEN_HEIGHT

class Camera:
    def __init__(self, world_width, world_height):
        self.x = 0
        self.y = 0
        self.world_width = world_width
        self.world_height = world_height
        
        # Daftar level zoom yang bisa dipilih (ukuran tile dalam piksel)
        self.zoom_levels = [2, 3, 5, 6, 8, 10, 15, 20] 
        self.zoom_index = 3 # Mulai dari zoom level ke-3 (TILE_SIZE = 6)
        self.tile_size = self.zoom_levels[self.zoom_index]

    def move(self, dx, dy):
        """Menggerakkan kamera dengan batas agar tidak keluar dari dunia."""
        self.x += dx
        self.y += dy

        # Batasi pergerakan kamera agar tidak keluar dari peta dunia
        self.x = max(0, min(self.x, self.world_width - self.get_visible_tiles_x()))
        self.y = max(0, min(self.y, self.world_height - self.get_visible_tiles_y()))

    def zoom_in(self):
        """Menaikkan level zoom (memperbesar)."""
        if self.zoom_index < len(self.zoom_levels) - 1:
            self.zoom_index += 1
            self._update_zoom()

    def zoom_out(self):
        """Menurunkan level zoom (memperkecil)."""
        if self.zoom_index > 0:
            self.zoom_index -= 1
            self._update_zoom()
            
    def _update_zoom(self):
        """Memperbarui ukuran tile dan menyesuaikan posisi kamera."""
        # Simpan posisi tengah layar sebelum zoom
        center_x_before = self.x + self.get_visible_tiles_x() / 2
        center_y_before = self.y + self.get_visible_tiles_y() / 2
        
        # Ubah ukuran tile
        self.tile_size = self.zoom_levels[self.zoom_index]

        # Sesuaikan posisi kamera agar titik tengah tetap sama (zoom ke tengah)
        self.x = center_x_before - self.get_visible_tiles_x() / 2
        self.y = center_y_before - self.get_visible_tiles_y() / 2
        self.move(0, 0) # Panggil move untuk memastikan tidak keluar batas

    def get_visible_tiles_x(self):
        # DIHAPUS: Impor lokal dari sini
        return SCREEN_WIDTH / self.tile_size

    def get_visible_tiles_y(self):
        # DIHAPUS: Impor lokal dari sini
        return SCREEN_HEIGHT / self.tile_size