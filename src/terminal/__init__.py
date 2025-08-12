# src/terminal/__init__.py

from config.animal_config import ANIMAL_SPECIES
from .command_handler import process_command
from .input_handler import handle_event
from .ui import draw_terminal

class Terminal:
    def __init__(self, font, game_settings):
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
        
        self.available_commands = ["spawn", "spawn_at_mouse", "list_animals", "clear", "help", "exit", "toggle_indicators"]
        self.game_settings = game_settings

        self.suggestion = ""
        self.SUGGESTION_COLOR = (128, 128, 128)

        # Kaitkan metode dari modul lain
        self.process_command = process_command
        self.handle_event = handle_event
        self.draw = draw_terminal

    def toggle(self):
        self.is_active = not self.is_active
        self.input_text = ""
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