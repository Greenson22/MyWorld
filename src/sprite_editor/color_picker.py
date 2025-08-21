# src/sprite_editor/color_picker.py

import pygame
from .config import DARK_GREY, WHITE, GREY, LIGHT_GREY

class ColorPicker:
    def __init__(self, x, y, initial_color=(255, 0, 0, 255)):
        self.rect = pygame.Rect(x, y, 200, 185)
        self.font = pygame.font.Font(None, 22)

        self.color = pygame.Color(*initial_color)
        self.hsv = list(self.color.hsva)
        self.sliders = []
        self.active_slider = None
        
        # Buat permukaan gradasi untuk setiap slider
        self.gradient_surfaces = [pygame.Surface((150, 15), pygame.SRCALPHA) for _ in range(4)]
        self.create_gradients()

        self.ok_button_rect = pygame.Rect(self.rect.x + 40, self.rect.y + 150, 60, 25)
        self.cancel_button_rect = pygame.Rect(self.rect.x + 110, self.rect.y + 150, 60, 25)

        for i in range(4):
            slider_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 40 + i * 25, 150, 15)
            self.sliders.append(slider_rect)

    def create_gradients(self):
        """Membuat atau memperbarui gradasi warna untuk setiap slider."""
        # 1. Hue Gradient (Selalu sama)
        for x in range(150):
            hue = (x / 149) * 360
            color = pygame.Color(0, 0, 0)
            color.hsva = (hue, 100, 100, 100)
            pygame.draw.line(self.gradient_surfaces[0], color, (x, 0), (x, 14))

        # 2. Saturation Gradient
        for x in range(150):
            saturation = (x / 149) * 100
            color = pygame.Color(0, 0, 0)
            color.hsva = (self.hsv[0], saturation, self.hsv[2], 100)
            pygame.draw.line(self.gradient_surfaces[1], color, (x, 0), (x, 14))
            
        # 3. Value Gradient
        for x in range(150):
            value = (x / 149) * 100
            color = pygame.Color(0, 0, 0)
            color.hsva = (self.hsv[0], self.hsv[1], value, 100)
            pygame.draw.line(self.gradient_surfaces[2], color, (x, 0), (x, 14))

        # 4. Alpha Gradient (dengan latar papan catur)
        self.gradient_surfaces[3].fill((0,0,0,0)) # Kosongkan dulu
        for x in range(150):
            alpha = (x / 149) * 100
            color = pygame.Color(0,0,0)
            color.hsva = (self.hsv[0], self.hsv[1], self.hsv[2], alpha)
            # Gambar latar papan catur
            if (x // 5) % 2 == 0:
                 pygame.draw.line(self.gradient_surfaces[3], (128,128,128), (x, 0), (x, 14))
            else:
                 pygame.draw.line(self.gradient_surfaces[3], (192,192,192), (x, 0), (x, 14))
            # Gambar gradasi warna di atasnya
            pygame.draw.line(self.gradient_surfaces[3], color, (x, 0), (x, 14))


    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return 'cancel'

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.ok_button_rect.collidepoint(event.pos):
                return 'ok'
            if self.cancel_button_rect.collidepoint(event.pos):
                return 'cancel'
            if not self.rect.collidepoint(event.pos):
                return 'cancel'

            self.active_slider = None
            for i, slider_rect in enumerate(self.sliders):
                if slider_rect.collidepoint(event.pos):
                    self.active_slider = i
                    self.update_color(event.pos)
                    break

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.active_slider = None

        if event.type == pygame.MOUSEMOTION and self.active_slider is not None:
            self.update_color(event.pos)

        return None

    def update_color(self, mouse_pos):
        slider_rect = self.sliders[self.active_slider]
        value = (mouse_pos[0] - slider_rect.x) / slider_rect.width
        value = max(0, min(1, value))

        if self.active_slider == 0: # Hue (0-360)
            self.hsv[0] = value * 360
        elif self.active_slider < 3: # Saturation & Value (0-100)
            self.hsv[self.active_slider] = value * 100
        else: # Alpha (0-100)
             self.hsv[3] = value * 100

        self.color.hsva = self.hsv
        # Perbarui gradasi S, V, A karena H, S, atau V mungkin berubah
        self.create_gradients()

    def draw(self, screen):
        pygame.draw.rect(screen, DARK_GREY, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 1)

        preview_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 10, 50, 20)
        pygame.draw.rect(screen, self.color, preview_rect)

        rgb_text = self.font.render(f"({self.color.r}, {self.color.g}, {self.color.b}, {self.color.a})", True, WHITE)
        screen.blit(rgb_text, (self.rect.x + 70, self.rect.y + 12))

        labels = ["H", "S", "V", "A"]
        max_values = [360, 100, 100, 100]
        for i, slider_rect in enumerate(self.sliders):
            # Gambar permukaan gradasi
            screen.blit(self.gradient_surfaces[i], slider_rect.topleft)
            
            current_value_ratio = self.hsv[i] / max_values[i]
            
            handle_pos = slider_rect.x + int(current_value_ratio * slider_rect.width)
            handle_rect = pygame.Rect(handle_pos - 3, slider_rect.y - 2, 6, slider_rect.height + 4)
            pygame.draw.rect(screen, LIGHT_GREY, handle_rect, 1) # Outline untuk handle

            label_surf = self.font.render(labels[i], True, WHITE)
            screen.blit(label_surf, (slider_rect.right + 10, slider_rect.y))

        pygame.draw.rect(screen, GREY, self.ok_button_rect)
        ok_text = self.font.render("OK", True, WHITE)
        screen.blit(ok_text, (self.ok_button_rect.centerx - 10, self.ok_button_rect.centery - 8))

        pygame.draw.rect(screen, GREY, self.cancel_button_rect)
        cancel_text = self.font.render("Batal", True, WHITE)
        screen.blit(cancel_text, (self.cancel_button_rect.centerx - 20, self.cancel_button_rect.centery - 8))