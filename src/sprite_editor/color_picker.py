# src/sprite_editor/color_picker.py

import pygame
from .config import DARK_GREY, WHITE, GREY, LIGHT_GREY

class ColorPicker:
    def __init__(self, x, y, initial_color=(255, 0, 0, 255)):
        self.rect = pygame.Rect(x, y, 200, 185) # Sedikit lebih tinggi untuk slider alpha
        self.font = pygame.font.Font(None, 22)

        self.color = pygame.Color(*initial_color)
        self.hsv = list(self.color.hsva) # Bekerja dengan HSVA
        self.sliders = []
        self.active_slider = None

        self.ok_button_rect = pygame.Rect(self.rect.x + 40, self.rect.y + 150, 60, 25)
        self.cancel_button_rect = pygame.Rect(self.rect.x + 110, self.rect.y + 150, 60, 25)

        for i in range(4): # 4 slider: H, S, V, A
            slider_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 40 + i * 25, 150, 15)
            self.sliders.append(slider_rect)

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
        else: # Alpha (0-255)
             self.hsv[3] = value * 100 # hsva's alpha is 0-100

        self.color.hsva = self.hsv


    def draw(self, screen):
        pygame.draw.rect(screen, DARK_GREY, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 1)

        preview_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 10, 50, 20)
        pygame.draw.rect(screen, self.color, preview_rect)

        # Menampilkan dalam format RGBA untuk familiaritas
        rgb_text = self.font.render(f"({self.color.r}, {self.color.g}, {self.color.b}, {self.color.a})", True, WHITE)
        screen.blit(rgb_text, (self.rect.x + 70, self.rect.y + 12))

        labels = ["H", "S", "V", "A"]
        max_values = [360, 100, 100, 100]
        for i, slider_rect in enumerate(self.sliders):
            pygame.draw.rect(screen, GREY, slider_rect)
            
            # Mendapatkan nilai saat ini (0-1)
            current_value_ratio = self.hsv[i] / max_values[i]
            
            handle_pos = slider_rect.x + int(current_value_ratio * slider_rect.width)
            handle_rect = pygame.Rect(handle_pos - 3, slider_rect.y - 2, 6, slider_rect.height + 4)
            pygame.draw.rect(screen, LIGHT_GREY, handle_rect)

            label_surf = self.font.render(labels[i], True, WHITE)
            screen.blit(label_surf, (slider_rect.right + 10, slider_rect.y))

        # Tombol OK & Batal
        pygame.draw.rect(screen, GREY, self.ok_button_rect)
        ok_text = self.font.render("OK", True, WHITE)
        screen.blit(ok_text, (self.ok_button_rect.centerx - 10, self.ok_button_rect.centery - 8))

        pygame.draw.rect(screen, GREY, self.cancel_button_rect)
        cancel_text = self.font.render("Batal", True, WHITE)
        screen.blit(cancel_text, (self.cancel_button_rect.centerx - 20, self.cancel_button_rect.centery - 8))