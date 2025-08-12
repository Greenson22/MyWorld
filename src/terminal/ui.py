# src/terminal/ui.py

import pygame

def draw_terminal(terminal, screen):
    """Menggambar terminal ke layar."""
    if not terminal.is_active:
        return

    time_now = pygame.time.get_ticks()
    if time_now - terminal.cursor_timer > terminal.CURSOR_BLINK_RATE:
        terminal.cursor_timer = time_now
        terminal.cursor_visible = not terminal.cursor_visible

    terminal_surface = pygame.Surface((screen.get_width(), screen.get_height() // 2), pygame.SRCALPHA)
    terminal_surface.fill(terminal.BG_COLOR)
    
    prompt = "> "
    
    # Gambar suggestion
    if terminal.suggestion:
        suggestion_surface = terminal.font.render(terminal.suggestion, True, terminal.SUGGESTION_COLOR)
        terminal_surface.blit(suggestion_surface, (10 + terminal.font.size(prompt)[0], terminal_surface.get_height() - 30))

    # Gambar input text dengan kursor
    input_surface_text = terminal.input_text
    if terminal.cursor_visible:
        input_surface_text += "_"
    
    input_surface = terminal.font.render(input_surface_text, True, terminal.TEXT_COLOR)
    
    # Gambar prompt
    full_prompt_surface = terminal.font.render(prompt, True, terminal.TEXT_COLOR)
    terminal_surface.blit(full_prompt_surface, (10, terminal_surface.get_height() - 30))
    terminal_surface.blit(input_surface, (10 + full_prompt_surface.get_width(), terminal_surface.get_height() - 30))
    
    # Gambar histori
    y_pos = terminal_surface.get_height() - 60
    for line in reversed(terminal.history):
        history_surface = terminal.font.render(line, True, terminal.TEXT_COLOR)
        terminal_surface.blit(history_surface, (10, y_pos))
        y_pos -= 20
        if y_pos < 0: break

    screen.blit(terminal_surface, (0, 0))