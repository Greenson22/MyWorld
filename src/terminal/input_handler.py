# src/terminal/input_handler.py

import pygame

def handle_event(terminal, event, world_data, animals, camera):
    """Menangani event input untuk terminal."""
    if not terminal.is_active:
        return

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RIGHT:
            if terminal.suggestion:
                terminal.input_text = terminal.suggestion
                terminal.update_suggestion()
                return

        if event.key == pygame.K_TAB:
            if terminal.suggestion:
                terminal.input_text = terminal.suggestion
                terminal.update_suggestion()
            else:
                terminal.autocomplete()
            return

        if event.key == pygame.K_ESCAPE:
            terminal.toggle()
            return
        
        if event.key == pygame.K_UP:
            if terminal.history_index < len(terminal.command_history):
                terminal.history_index += 1
                terminal.input_text = terminal.command_history[-terminal.history_index]
            terminal.update_suggestion()
            return
        
        if event.key == pygame.K_DOWN:
            if terminal.history_index > 1:
                terminal.history_index -= 1
                terminal.input_text = terminal.command_history[-terminal.history_index]
            else:
                terminal.history_index = 0
                terminal.input_text = ""
            terminal.update_suggestion()
            return

        if event.key == pygame.K_RETURN:
            # --- PERBAIKAN ---
            # Teruskan 'terminal' sebagai argumen pertama secara eksplisit
            terminal.process_command(terminal, world_data, animals, camera)
            terminal.input_text = ""
        elif event.key == pygame.K_BACKSPACE:
            terminal.input_text = terminal.input_text[:-1]
        else:
            terminal.input_text += event.unicode
        
        terminal.history_index = 0
        terminal.update_suggestion()