# src/terminal.py (Versi Diperbarui)

import pygame
from config import ANIMAL_SPECIES
from world_generator import spawn_animal_at

class Terminal:
    def __init__(self, font):
        self.is_active = False
        self.input_text = ""
        self.font = font
        self.history = []
        self.command_history = [] # Menyimpan riwayat perintah yang diketik
        self.history_index = 0    # Indeks untuk navigasi riwayat perintah
        self.TEXT_COLOR = (255, 255, 255)
        self.BG_COLOR = (0, 0, 0, 180) # Hitam dengan transparansi

    def toggle(self):
        """Mengaktifkan atau menonaktifkan terminal."""
        self.is_active = not self.is_active
        self.input_text = ""      # Reset input setiap kali dibuka/ditutup
        self.history_index = 0    # Reset posisi riwayat

    def handle_event(self, event, world_data, animals):
        """Menangani input keyboard saat terminal aktif."""
        if not self.is_active:
            return

        if event.type == pygame.KEYDOWN:
            # --- FITUR BARU: KELUAR DENGAN TOMBOL ESC ---
            if event.key == pygame.K_ESCAPE:
                self.toggle()
                return
            
            # --- FITUR BARU: NAVIGASI RIWAYAT PERINTAH ---
            if event.key == pygame.K_UP:
                if self.history_index < len(self.command_history):
                    self.history_index += 1
                    # Ambil perintah dari belakang list
                    self.input_text = self.command_history[-self.history_index]
                return
            
            if event.key == pygame.K_DOWN:
                if self.history_index > 1:
                    self.history_index -= 1
                    self.input_text = self.command_history[-self.history_index]
                else:
                    # Kembali ke input kosong jika sudah di perintah terbaru
                    self.history_index = 0
                    self.input_text = ""
                return

            if event.key == pygame.K_RETURN:
                self.process_command(world_data, animals)
                self.input_text = ""
                self.history_index = 0 # Reset riwayat setelah enter
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            else:
                self.input_text += event.unicode
                # Jika mulai mengetik, keluar dari mode navigasi riwayat
                self.history_index = 0 


    def process_command(self, world_data, animals):
        """Mem-parsing dan mengeksekusi perintah dari input."""
        command = self.input_text.strip().lower()
        self.history.append(f"> {command}")
        
        # --- PERUBAHAN: SIMPAN PERINTAH KE RIWAYAT ---
        if command: # Hanya simpan jika perintah tidak kosong
            # Hindari duplikat perintah terakhir
            if not self.command_history or self.command_history[-1] != command:
                self.command_history.append(command)
        
        parts = command.split()
        if not parts:
            return

        cmd = parts[0]
        args = parts[1:]

        if cmd == "spawn":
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

        if len(self.history) > 15:
            self.history.pop(0)


    def draw(self, screen):
        """Menggambar antarmuka terminal ke layar."""
        if not self.is_active:
            return

        terminal_surface = pygame.Surface((screen.get_width(), screen.get_height() // 2), pygame.SRCALPHA)
        terminal_surface.fill(self.BG_COLOR)
        
        input_prompt = self.font.render(f"> {self.input_text}", True, self.TEXT_COLOR)
        terminal_surface.blit(input_prompt, (10, terminal_surface.get_height() - 30))

        y_pos = terminal_surface.get_height() - 60
        for line in reversed(self.history):
            history_surface = self.font.render(line, True, self.TEXT_COLOR)
            terminal_surface.blit(history_surface, (10, y_pos))
            y_pos -= 20
            if y_pos < 0: break

        screen.blit(terminal_surface, (0, 0))