# src/sprite_editor/color_picker.py

import pygame
from .config import DARK_GREY, WHITE, GREY, LIGHT_GREY

class ColorPicker:
    def __init__(self, x, y, initial_color=(255, 0, 0)):
        self.rect = pygame.Rect(x, y, 200, 160)
        self.font = pygame.font.Font(None, 22)
        self.color = list(initial_color)
        self.sliders = []
        self.active_slider = None
        self.ok_button_rect = pygame.Rect(self.rect.x + 70, self.rect.y + 125, 60, 25)

        for i in range(3):
            slider_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 40 + i * 25, 150, 15)
            self.sliders.append(slider_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.ok_button_rect.collidepoint(event.pos):
                return True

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
        
        return False

    def update_color(self, mouse_pos):
        slider_rect = self.sliders[self.active_slider]
        value = (mouse_pos[0] - slider_rect.x) / slider_rect.width
        value = max(0, min(1, value))
        self.color[self.active_slider] = int(value * 255)

    def draw(self, screen):
        pygame.draw.rect(screen, DARK_GREY, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 1)

        preview_rect = pygame.Rect(self.rect.x + 10, self.rect.y + 10, 50, 20)
        pygame.draw.rect(screen, self.color, preview_rect)

        rgb_text = self.font.render(f"({self.color[0]}, {self.color[1]}, {self.color[2]})", True, WHITE)
        screen.blit(rgb_text, (self.rect.x + 70, self.rect.y + 12))

        labels = ["R", "G", "B"]
        for i, slider_rect in enumerate(self.sliders):
            pygame.draw.rect(screen, GREY, slider_rect)
            
            handle_pos = slider_rect.x + int((self.color[i] / 255) * slider_rect.width)
            handle_rect = pygame.Rect(handle_pos - 3, slider_rect.y - 2, 6, slider_rect.height + 4)
            pygame.draw.rect(screen, LIGHT_GREY, handle_rect)
            
            label_surf = self.font.render(labels[i], True, WHITE)
            screen.blit(label_surf, (slider_rect.right + 10, slider_rect.y))
        
        pygame.draw.rect(screen, GREY, self.ok_button_rect)
        ok_text = self.font.render("OK", True, WHITE)
        screen.blit(ok_text, (self.ok_button_rect.centerx - 10, self.ok_button_rect.centery - 8))