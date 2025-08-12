# src/terminal.py (Versi Diperbarui dengan Perintah Indikator)

import pygame
from config.animal_config import ANIMAL_SPECIES
from world_generator import spawn_animal_at, find_random_spawnable_location

class Terminal:
    def __init__(self, font, game_settings):
        # ... (atribut lain tidak berubah) ...
        self.is_active = False
        self.input_text = ""
        self.font = font
        self.history = []
        self.command_history = []
        self.history_index = 0
        self.TEXT_COLOR = (255, 255, 255)
        self.BG_COLOR = (0, 0, 0, 180)
        self.cursor_visible = True
        self.cursor_timer = 0
        self.CURSOR_BLINK_RATE = 500
        
        # --- BARU: Tambahkan perintah dan simpan game_settings ---
        self.available_commands = ["spawn", "spawn_at_mouse", "list_animals", "clear", "help", "exit", "toggle_indicators"]
        self.game_settings = game_settings
        # ------------------------------------------------------

        self.suggestion = ""
        self.SUGGESTION_COLOR = (128, 128, 128)

    # ... (metode toggle, handle_event, update_suggestion, autocomplete tidak berubah) ...
    def toggle(self):
        self.is_active = not self.is_active
        self.input_text = ""
        self.update_suggestion()

    def handle_event(self, event, world_data, animals, camera):
        if not self.is_active:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                if self.suggestion:
                    self.input_text = self.suggestion
                    self.update_suggestion()
                    return

            if event.key == pygame.K_TAB:
                if self.suggestion:
                    self.input_text = self.suggestion
                    self.update_suggestion()
                else:
                    self.autocomplete()
                return

            if event.key == pygame.K_ESCAPE:
                self.toggle()
                return
            
            if event.key == pygame.K_UP:
                if self.history_index < len(self.command_history):
                    self.history_index += 1
                    self.input_text = self.command_history[-self.history_index]
                self.update_suggestion()
                return
            
            if event.key == pygame.K_DOWN:
                if self.history_index > 1:
                    self.history_index -= 1
                    self.input_text = self.command_history[-self.history_index]
                else:
                    self.history_index = 0
                    self.input_text = ""
                self.update_suggestion()
                return

            if event.key == pygame.K_RETURN:
                self.process_command(world_data, animals, camera)
                self.input_text = ""
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            else:
                self.input_text += event.unicode
            
            self.history_index = 0
            self.update_suggestion()

    def update_suggestion(self):
        self.suggestion = ""
        if not self.input_text:
            return

        parts = self.input_text.split(" ")
        word_to_complete = parts[-1].lower()

        if not word_to_complete:
            return
            
        if len(parts) == 1:
            matches = [cmd for cmd in self.available_commands if cmd.startswith(word_to_complete)]
            if matches:
                self.suggestion = matches[0] + self.input_text[len(word_to_complete):]
        
        elif len(parts) > 1:
            command = parts[0].lower()
            if command in ["spawn", "spawn_at_mouse"]:
                available_species = [s.lower() for s in ANIMAL_SPECIES.keys()]
                matches = [sp for sp in available_species if sp.startswith(word_to_complete)]
                if matches:
                    parts[-1] = matches[0]
                    self.suggestion = " ".join(parts)

        if self.suggestion.lower() == self.input_text.lower():
            self.suggestion = ""
            
    def autocomplete(self):
        parts = self.input_text.split()
        if not parts or self.input_text.endswith(' '):
            return

        word_to_complete = parts[-1]
        
        if len(parts) == 1:
            matches = [cmd for cmd in self.available_commands if cmd.startswith(word_to_complete)]
            if len(matches) > 1: self.history.append("Pilihan: " + ", ".join(matches))

        elif len(parts) >= 2:
            command = parts[0]
            if command in ["spawn", "spawn_at_mouse"]:
                available_species = [s.lower() for s in ANIMAL_SPECIES.keys()]
                matches = [sp for sp in available_species if sp.startswith(word_to_complete)]
                if len(matches) > 1: self.history.append("Spesies: " + ", ".join(matches))

    def process_command(self, world_data, animals, camera):
        command = self.input_text.strip().lower()
        self.history.append(f"> {command}")
        
        if command:
            if not self.command_history or self.command_history[-1] != command:
                self.command_history.append(command)
        
        parts = command.split()
        if not parts:
            self.update_suggestion()
            return

        cmd = parts[0]
        args = parts[1:]

        # ... (logika perintah 'spawn', 'spawn_at_mouse', 'list_animals' tidak berubah) ...
        if cmd == "spawn":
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
            self.history.append("  toggle_indicators           - Mengaktifkan/mematikan bar status hewan.")
            self.history.append("  clear                       - Membersihkan histori terminal.")
            self.history.append("  exit                        - Menutup terminal.")

        # --- BARU: Logika untuk perintah 'toggle_indicators' ---
        elif cmd == "toggle_indicators":
            self.game_settings["show_indicators"] = not self.game_settings["show_indicators"]
            status = "diaktifkan" if self.game_settings["show_indicators"] else "dinonaktifkan"
            self.history.append(f"Indikator status hewan telah {status}.")
        # ----------------------------------------------------

        elif cmd == "exit":
            self.toggle()

        else:
            self.history.append(f"Perintah tidak dikenal: '{cmd}'. Ketik 'help' untuk bantuan.")

        if len(self.history) > 15:
            self.history.pop(0)
        
        self.update_suggestion()

    def draw(self, screen):
        # ... (Metode draw tidak berubah) ...
        if not self.is_active:
            return

        time_now = pygame.time.get_ticks()
        if time_now - self.cursor_timer > self.CURSOR_BLINK_RATE:
            self.cursor_timer = time_now
            self.cursor_visible = not self.cursor_visible

        terminal_surface = pygame.Surface((screen.get_width(), screen.get_height() // 2), pygame.SRCALPHA)
        terminal_surface.fill(self.BG_COLOR)
        
        prompt = "> "
        
        if self.suggestion:
            suggestion_surface = self.font.render(self.suggestion, True, self.SUGGESTION_COLOR)
            terminal_surface.blit(suggestion_surface, (10 + self.font.size(prompt)[0], terminal_surface.get_height() - 30))

        input_surface_text = self.input_text
        if self.cursor_visible:
            input_surface_text += "_"
        
        input_surface = self.font.render(input_surface_text, True, self.TEXT_COLOR)
        
        full_prompt_surface = self.font.render(prompt, True, self.TEXT_COLOR)
        terminal_surface.blit(full_prompt_surface, (10, terminal_surface.get_height() - 30))
        terminal_surface.blit(input_surface, (10 + full_prompt_surface.get_width(), terminal_surface.get_height() - 30))
        
        y_pos = terminal_surface.get_height() - 60
        for line in reversed(self.history):
            history_surface = self.font.render(line, True, self.TEXT_COLOR)
            terminal_surface.blit(history_surface, (10, y_pos))
            y_pos -= 20
            if y_pos < 0: break

        screen.blit(terminal_surface, (0, 0))