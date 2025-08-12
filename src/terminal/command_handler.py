# src/terminal/command_handler.py

from world_generator import spawn_animal_at, find_random_spawnable_location
from config.animal_config import ANIMAL_SPECIES
import pygame

def process_command(terminal, world_data, animals, camera):
    """Memproses perintah yang dimasukkan oleh pengguna."""
    command = terminal.input_text.strip().lower()
    terminal.history.append(f"> {command}")
    
    if command:
        if not terminal.command_history or terminal.command_history[-1] != command:
            terminal.command_history.append(command)
    
    parts = command.split()
    if not parts:
        terminal.update_suggestion()
        return

    cmd = parts[0]
    args = parts[1:]

    command_functions = {
        "spawn": handle_spawn,
        "spawn_at_mouse": handle_spawn_at_mouse,
        "list_animals": handle_list_animals,
        "clear": handle_clear,
        "help": handle_help,
        "toggle_indicators": handle_toggle_indicators,
        "exit": handle_exit,
    }

    if cmd in command_functions:
        command_functions[cmd](terminal, args, world_data, animals, camera)
    else:
        terminal.history.append(f"Perintah tidak dikenal: '{cmd}'. Ketik 'help' untuk bantuan.")

    if len(terminal.history) > 15:
        terminal.history.pop(0)
    
    terminal.update_suggestion()

def handle_spawn(terminal, args, world_data, animals, camera):
    if len(args) == 2:
        species = args[0].upper()
        try:
            amount = int(args[1])
            if species not in ANIMAL_SPECIES:
                terminal.history.append(f"Error: Spesies '{species}' tidak dikenal.")
                return

            spawned_count = 0
            for _ in range(amount):
                location = find_random_spawnable_location(world_data)
                if location:
                    x, y = location
                    spawn_animal_at(world_data, animals, species, x, y)
                    spawned_count += 1
            
            terminal.history.append(f"Berhasil spawn {spawned_count}/{amount} {species.lower()}.")

        except ValueError:
            terminal.history.append("Error: Jumlah harus berupa angka.")
    elif len(args) == 3:
        species = args[0].upper()
        try:
            x, y = int(args[1]), int(args[2])
            if species in ANIMAL_SPECIES:
                result = spawn_animal_at(world_data, animals, species, x, y)
                terminal.history.append(result)
            else:
                terminal.history.append(f"Error: Spesies '{species}' tidak dikenal.")
        except ValueError:
            terminal.history.append("Error: Koordinat harus berupa angka.")
    else:
        terminal.history.append("Error: Gunakan format -> spawn <sp> <jumlah> atau spawn <sp> <x> <y>")

def handle_spawn_at_mouse(terminal, args, world_data, animals, camera):
    if len(args) == 1:
        species = args[0].upper()
        if species in ANIMAL_SPECIES:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            world_x = int(camera.x + mouse_x / camera.tile_size)
            world_y = int(camera.y + mouse_y / camera.tile_size)
            result = spawn_animal_at(world_data, animals, species, world_x, world_y)
            terminal.history.append(result)
        else:
            terminal.history.append(f"Error: Spesies '{species}' tidak dikenal.")
    else:
        terminal.history.append("Error: Gunakan format -> spawn_at_mouse <species>")

def handle_list_animals(terminal, args, world_data, animals, camera):
    terminal.history.append("Spesies hewan yang tersedia:")
    for species_name in ANIMAL_SPECIES.keys():
        terminal.history.append(f"  - {species_name.lower()}")

def handle_clear(terminal, args, world_data, animals, camera):
    terminal.history.clear()

def handle_help(terminal, args, world_data, animals, camera):
    terminal.history.append("Perintah yang tersedia:")
    terminal.history.append("  spawn <sp> <jumlah>       - Memunculkan beberapa hewan acak.")
    terminal.history.append("  spawn <sp> <x> <y>        - Memunculkan hewan di koordinat.")
    terminal.history.append("  spawn_at_mouse <sp>       - Memunculkan hewan di posisi mouse.")
    terminal.history.append("  list_animals                - Menampilkan daftar hewan.")
    terminal.history.append("  toggle_indicators           - Mengaktifkan/mematikan bar status hewan.")
    terminal.history.append("  clear                       - Membersihkan histori terminal.")
    terminal.history.append("  exit                        - Menutup terminal.")

def handle_toggle_indicators(terminal, args, world_data, animals, camera):
    terminal.game_settings["show_indicators"] = not terminal.game_settings["show_indicators"]
    status = "diaktifkan" if terminal.game_settings["show_indicators"] else "dinonaktifkan"
    terminal.history.append(f"Indikator status hewan telah {status}.")

def handle_exit(terminal, args, world_data, animals, camera):
    terminal.toggle()