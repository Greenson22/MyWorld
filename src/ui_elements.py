# src/ui_elements.py
import pygame

class AnimalInfoBox:
    """
    Menampilkan kotak dialog dengan informasi tentang hewan yang dipilih.
    """
    def __init__(self, animal, font):
        self.animal = animal
        self.font = font
        self.BG_COLOR = (0, 0, 0, 200)
        self.TEXT_COLOR = (255, 255, 255)
        self.BORDER_COLOR = (255, 255, 255)
        self.active = True

    def draw(self, screen):
        """Menggambar kotak info ke layar."""
        if not self.active or not self.animal.is_alive:
            self.active = False
            return

        # Ambil data terbaru dari hewan
        info = self.animal.get_info()

        # Siapkan teks yang akan ditampilkan
        lines = [
            f"Species: {info['species']}",
            f"Health: {info['health']}/{info['max_health']}",
            f"Stamina: {int(info['stamina'])}/{info['max_stamina']}",
            f"State: {info['state']}"
        ]

        # Render setiap baris teks
        line_surfaces = [self.font.render(line, True, self.TEXT_COLOR) for line in lines]
        
        # Tentukan ukuran kotak berdasarkan teks
        box_width = max(s.get_width() for s in line_surfaces) + 20
        box_height = sum(s.get_height() for s in line_surfaces) + 20
        
        # Posisikan kotak di dekat kursor mouse
        mouse_x, mouse_y = pygame.mouse.get_pos()
        box_x, box_y = mouse_x + 15, mouse_y + 15

        # Pastikan kotak tidak keluar dari layar
        screen_width, screen_height = screen.get_size()
        if box_x + box_width > screen_width:
            box_x = mouse_x - box_width - 15
        if box_y + box_height > screen_height:
            box_y = mouse_y - box_height - 15

        # Gambar latar belakang dan border kotak
        info_surface = pygame.Surface((box_width, box_height), pygame.SRCALPHA)
        info_surface.fill(self.BG_COLOR)
        pygame.draw.rect(info_surface, self.BORDER_COLOR, info_surface.get_rect(), 1)

        # Tampilkan teks di dalam kotak
        current_y = 10
        for surface in line_surfaces:
            info_surface.blit(surface, (10, current_y))
            current_y += surface.get_height()

        screen.blit(info_surface, (box_x, box_y))