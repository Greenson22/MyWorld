# src/terminal.py (Versi Diperbarui)

import pygame
from config import ANIMAL_SPECIES
# Impor fungsi baru dari world_generator
from world_generator import spawn_animal_at, find_random_spawnable_location

class Terminal:
    def __init__(self, font):
        self.is_active = False
        self.input_text = ""
        self.font = font
        self.history = []
        self.command_history = []
        self.history_index = 0
        self.TEXT_COLOR = (255, 255, 255)
        self.BG_COLOR = (0, 0, 0, 180)
        # --- Atribut untuk kursor berkedip ---
        self.cursor_visible = True
        self.cursor_timer = 0
        self.CURSOR_BLINK_RATE = 500 # dalam milidetik

    def toggle(self):
        self.is_active = not self.is_active
        self.input_text = ""
        self.history_index = 0

    def handle_event(self, event, world_data, animals, camera):
        if not self.is_active:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.toggle()
                return
            
            if event.key == pygame.K_UP:
                if self.history_index < len(self.command_history):
                    self.history_index += 1
                    self.input_text = self.command_history[-self.history_index]
                return
            
            if event.key == pygame.K_DOWN:
                if self.history_index > 1:
                    self.history_index -= 1
                    self.input_text = self.command_history[-self.history_index]
                else:
                    self.history_index = 0
                    self.input_text = ""
                return

            if event.key == pygame.K_RETURN:
                self.process_command(world_data, animals, camera)
                self.input_text = ""
                self.history_index = 0
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            else:
                self.input_text += event.unicode
                self.history_index = 0

    def process_command(self, world_data, animals, camera):
        command = self.input_text.strip().lower()
        self.history.append(f"> {command}")
        
        if command:
            if not self.command_history or self.command_history[-1] != command:
                self.command_history.append(command)
        
        parts = command.split()
        if not parts:
            return

        cmd = parts[0]
        args = parts[1:]

        if cmd == "spawn":
            # --- LOGIKA BARU: SPAWN BANYAK HEWAN ---
            if len(args) == 2:
                species = args[0].upper()
                try:
                    amount = int(args[1])
                    if species not in ANIMAL_SPECIES:
                        self.history.append(f"Error: Spesies '{species}' tidak dikenal.")
                        return

                    spawned_count = 0
                    for _ in range(amount):
                        location = find_random_spawnable_location(world_data)
                        if location:
                            x, y = location
                            spawn_animal_at(world_data, animals, species, x, y)
                            spawned_count += 1
                    
                    self.history.append(f"Berhasil spawn {spawned_count}/{amount} {species.lower()}.")

                except ValueError:
                    self.history.append("Error: Jumlah harus berupa angka.")
            # --- Logika lama tetap berfungsi ---
            elif len(args) == 3:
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
                self.history.append("Error: Gunakan format -> spawn <sp> <jumlah> atau spawn <sp> <x> <y>")
        
        elif cmd == "spawn_at_mouse":
            # ... (logika tidak berubah)
            if len(args) == 1:
                species = args[0].upper()
                if species in ANIMAL_SPECIES:
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    world_x = int(camera.x + mouse_x / camera.tile_size)
                    world_y = int(camera.y + mouse_y / camera.tile_size)
                    result = spawn_animal_at(world_data, animals, species, world_x, world_y)
                    self.history.append(result)
                else:
                    self.history.append(f"Error: Spesies '{species}' tidak dikenal.")
            else:
                self.history.append("Error: Gunakan format -> spawn_at_mouse <species>")
        
        elif cmd == "list_animals":
            self.history.append("Spesies hewan yang tersedia:")
            for species_name in ANIMAL_SPECIES.keys():
                self.history.append(f"  - {species_name.lower()}")

        elif cmd == "clear":
            self.history.clear()

        elif cmd == "help":
            self.history.append("Perintah yang tersedia:")
            self.history.append("  spawn <sp> <jumlah>       - Memunculkan beberapa hewan acak.")
            self.history.append("  spawn <sp> <x> <y>        - Memunculkan hewan di koordinat.")
            self.history.append("  spawn_at_mouse <sp>       - Memunculkan hewan di posisi mouse.")
            self.history.append("  list_animals                - Menampilkan daftar hewan.")
            self.history.append("  clear                       - Membersihkan histori terminal.")
            self.history.append("  exit                        - Menutup terminal.")

        elif cmd == "exit":
            self.toggle()

        else:
            self.history.append(f"Perintah tidak dikenal: '{cmd}'. Ketik 'help' untuk bantuan.")

        if len(self.history) > 15:
            self.history.pop(0)

    def draw(self, screen):
        if not self.is_active:
            return

        # --- LOGIKA KURSOR BERKEDIP ---
        time_now = pygame.time.get_ticks()
        if time_now - self.cursor_timer > self.CURSOR_BLINK_RATE:
            self.cursor_timer = time_now
            self.cursor_visible = not self.cursor_visible

        terminal_surface = pygame.Surface((screen.get_width(), screen.get_height() // 2), pygame.SRCALPHA)
        terminal_surface.fill(self.BG_COLOR)
        
        # Tampilkan kursor jika visible
        prompt_text = f"> {self.input_text}"
        if self.cursor_visible:
            prompt_text += "_"
            
        input_prompt = self.font.render(prompt_text, True, self.TEXT_COLOR)
        terminal_surface.blit(input_prompt, (10, terminal_surface.get_height() - 30))

        y_pos = terminal_surface.get_height() - 60
        for line in reversed(self.history):
            history_surface = self.font.render(line, True, self.TEXT_COLOR)
            terminal_surface.blit(history_surface, (10, y_pos))
            y_pos -= 20
            if y_pos < 0: break

        screen.blit(terminal_surface, (0, 0))