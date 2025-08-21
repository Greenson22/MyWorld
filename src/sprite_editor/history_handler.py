# src/sprite_editor/history_handler.py

import copy

class HistoryHandler:
    """Mengelola state history untuk fungsionalitas undo dan redo."""
    def __init__(self):
        self.history = []
        self.redo_stack = []
        self.max_history_size = 30

    def reset(self, initial_grid_data):
        """Mereset histori dengan state awal."""
        self.history.clear()
        self.redo_stack.clear()
        self.add_state(initial_grid_data)

    def add_state(self, grid_data):
        """Menambahkan state grid baru ke histori."""
        self.history.append(copy.deepcopy(grid_data))
        self.redo_stack.clear()
        if len(self.history) > self.max_history_size:
            self.history.pop(0)

    def undo(self, current_grid_data):
        """Mengembalikan state grid sebelumnya."""
        if len(self.history) > 1:
            self.redo_stack.append(self.history.pop())
            return copy.deepcopy(self.history[-1])
        return current_grid_data

    def redo(self, current_grid_data):
        """Mengembalikan state grid yang sudah di-undo."""
        if self.redo_stack:
            state_to_restore = self.redo_stack.pop()
            self.history.append(state_to_restore)
            return copy.deepcopy(state_to_restore)
        return current_grid_data