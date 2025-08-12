# src/terminal.py

import pygame
from config import ANIMAL_SPECIES
from world_generator import spawn_animal_at

class Terminal:
    def __init__(self, font):
        self.is_active = False
        self.input_text = ""
        self.font = font
        self.history = []
        self.TEXT_COLOR = (255, 255, 255)
        self.BG_COLOR = (0, 0, 0, 180) # Hitam dengan transparansi

    def toggle(self):
        """Mengaktifkan atau menonaktifkan terminal."""
        self.is_active = not self.is_active
        self.input_text = "" # Reset input setiap kali dibuka

    def handle_event(self, event, world_data, animals):
        """Menangani input keyboard saat terminal aktif."""
        if not self.is_active:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.process_command(world_data, animals)
                self.input_text = ""
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            else:
                self.input_text += event.unicode

    def process_command(self, world_data, animals):
        """Mem-parsing dan mengeksekusi perintah dari input."""
        command = self.input_text.strip().lower()
        self.history.append(f"> {command}")
        
        parts = command.split()
        if not parts:
            return

        cmd = parts[0]
        args = parts[1:]

        if cmd == "spawn":
            # Perintah: spawn <species> <x> <y>
            if len(args) == 3:
                species = args[0].upper()
                try:
                    x, y = int(args[1]), int(args[2])
                    if species in ANIMAL_SPECIES:
                        result = spawn_animal_at(world_data, animals, species, x, y)
                        self.history.append(result)
                    else:
                        self.history.append(f"Error: Spesies '{species}' tidak dikenal.")
                except ValueError:
                    self.history.append("Error: Koordinat harus berupa angka.")
            else:
                self.history.append("Error: Gunakan format -> spawn <species> <x> <y>")
        
        elif cmd == "clear":
            self.history.clear()

        elif cmd == "help":
            self.history.append("Perintah yang tersedia:")
            self.history.append("  spawn <species> <x> <y>  - Memunculkan hewan.")
            self.history.append("  clear                      - Membersihkan histori terminal.")
            self.history.append("  exit                       - Menutup terminal.")

        elif cmd == "exit":
            self.toggle()

        else:
            self.history.append(f"Perintah tidak dikenal: '{cmd}'. Ketik 'help' untuk bantuan.")

        # Batasi panjang histori agar tidak terlalu banyak
        if len(self.history) > 15:
            self.history.pop(0)


    def draw(self, screen):
        """Menggambar antarmuka terminal ke layar."""
        if not self.is_active:
            return

        # Buat permukaan semi-transparan untuk latar belakang
        terminal_surface = pygame.Surface((screen.get_width(), screen.get_height() // 2), pygame.SRCALPHA)
        terminal_surface.fill(self.BG_COLOR)
        
        # Gambar input text saat ini
        input_prompt = self.font.render(f"> {self.input_text}", True, self.TEXT_COLOR)
        terminal_surface.blit(input_prompt, (10, terminal_surface.get_height() - 30))

        # Gambar histori perintah
        y_pos = terminal_surface.get_height() - 60
        for line in reversed(self.history):
            history_surface = self.font.render(line, True, self.TEXT_COLOR)
            terminal_surface.blit(history_surface, (10, y_pos))
            y_pos -= 20
            if y_pos < 0: break

        screen.blit(terminal_surface, (0, 0))