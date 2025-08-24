# src/sprite_editor/input_handler.py

import pygame
from .config import CELL_SIZE, TOOLBAR_HEIGHT
from .color_picker import ColorPicker
from .ui import (
    get_palette_rect,
    get_background_rect,
    get_mode_button_rect,
    get_save_button_rect
)
from . import file_handler, clipboard_handler

class InputHandler:
    def __init__(self, state, history_handler, editor):
        self.state = state
        self.history = history_handler
        self.editor = editor

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if self.state.color_picker:
                self.handle_color_picker_events(event)
            else:
                self.handle_main_editor_events(event)
        return True

    def handle_color_picker_events(self, event):
        result = self.state.color_picker.handle_event(event)
        
        if result == 'ok':
            final_color = self.state.color_picker.color.r, self.state.color_picker.color.g, self.state.color_picker.color.b, self.state.color_picker.color.a

            if self.state.is_editing_background:
                self.state.background_color = final_color
            else:
                self.state.current_palette[self.state.editing_color_index] = list(final_color)
            
            self.state.color_picker = None
            self.state.editing_color_index = -1
            self.state.is_editing_background = False
        elif result == 'cancel':
            self.state.color_picker = None
            self.state.editing_color_index = -1
            self.state.is_editing_background = False

    def handle_main_editor_events(self, event):
        keys = pygame.key.get_pressed()
        ctrl_pressed = keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]
        shift_pressed = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]

        if event.type == pygame.KEYDOWN:
            self.handle_key_down(event, ctrl_pressed, shift_pressed)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_mouse_down(event, ctrl_pressed)

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.state.is_selecting = False
        
        if event.type == pygame.MOUSEMOTION:
            self.handle_mouse_motion(event, ctrl_pressed)

    def handle_key_down(self, event, ctrl, shift):
        if event.key == pygame.K_TAB:
            self.state.switch_mode()
            self.editor.update_screen_size()
            file_handler.load_data(self.state, self.history)
            self.editor.set_status_message("Mode diubah.")
            return

        if ctrl:
            if event.key == pygame.K_c:
                clipboard_handler.copy_selection_to_clipboard(self.state)
                self.editor.set_status_message("Piksel disalin!")
            if event.key == pygame.K_v:
                if clipboard_handler.paste_from_clipboard(self.state):
                    self.history.add_state(self.state.grid_data)
                    self.editor.set_status_message("Piksel ditempel!")
            if event.key == pygame.K_z:
                self.state.grid_data = self.history.undo(self.state.grid_data) if not shift else self.history.redo(self.state.grid_data)
                self.editor.set_status_message("Undo/Redo.")
            if event.key == pygame.K_y:
                self.state.grid_data = self.history.redo(self.state.grid_data)
                self.editor.set_status_message("Redo.")
        else:
            if event.key == pygame.K_s: 
                file_handler.save_data(self.state)
                self.editor.set_status_message("Data disimpan.")
            if event.key in {pygame.K_LEFT, pygame.K_RIGHT}:
                if self.state.is_editing_animal:
                    self.state.current_index = (self.state.current_index + (1 if event.key == pygame.K_RIGHT else -1)) % len(self.state.animal_list)
                else:
                    self.state.current_index = (self.state.current_index + (1 if event.key == pygame.K_RIGHT else -1)) % len(self.state.biome_list)
                file_handler.load_data(self.state, self.history)
                self.editor.set_status_message("Item diubah.")
            if self.state.is_editing_animal and event.key in {pygame.K_UP, pygame.K_DOWN}:
                self.state.current_sprite_type_index = (self.state.current_sprite_type_index + (1 if event.key == pygame.K_DOWN else -1)) % len(self.state.sprite_keys)
                file_handler.load_data(self.state, self.history)
                self.editor.set_status_message("Animasi diubah.")
            if event.key == pygame.K_ESCAPE:
                self.state.selection_start = None
                self.state.selection_end = None
                self.editor.set_status_message("Seleksi dihapus.")
    
    def handle_mouse_down(self, event, ctrl):
        x, y = event.pos
        grid_x, grid_y = x // CELL_SIZE, (y - TOOLBAR_HEIGHT) // CELL_SIZE
        
        in_grid = (TOOLBAR_HEIGHT <= y < (self.state.grid_height * CELL_SIZE + TOOLBAR_HEIGHT) and
                   0 <= x < self.state.grid_width * CELL_SIZE)

        if event.button == 1:
            if ctrl and in_grid and self.state.is_editing_animal:
                self.state.is_selecting = True
                self.state.selection_start = (grid_x, grid_y)
                self.state.selection_end = (grid_x, grid_y)
            elif in_grid:
                self.state.grid_data[grid_y][grid_x] = self.state.selected_color_index
            else:
                # Cek klik UI
                # Tombol Mode
                if get_mode_button_rect().collidepoint(event.pos):
                    self.state.switch_mode()
                    self.editor.update_screen_size()
                    file_handler.load_data(self.state, self.history)
                    self.editor.set_status_message("Mode diubah.")
                # Tombol Simpan
                elif get_save_button_rect().collidepoint(event.pos):
                    file_handler.save_data(self.state)
                    self.editor.set_status_message("Data disimpan.")
                # Palet dan Background
                for i, _ in enumerate(self.state.current_palette):
                    if get_palette_rect(self.state, i).collidepoint(event.pos):
                        self.state.selected_color_index = i + 1
                        if pygame.time.get_ticks() - self.state.last_click_time < 300:
                            self.state.editing_color_index = i
                            pos = get_palette_rect(self.state, i).topright
                            self.state.color_picker = ColorPicker(pos[0] + 5, pos[1], self.state.current_palette[i])
                        self.state.last_click_time = pygame.time.get_ticks()
                if get_background_rect(self.state).collidepoint(event.pos): 
                    self.state.is_editing_background = True
                    pos = get_background_rect(self.state).topright
                    self.state.color_picker = ColorPicker(pos[0] + 5, pos[1], self.state.background_color)
                
            self.history.add_state(self.state.grid_data)

        elif event.button == 3 and in_grid:
            self.state.grid_data[grid_y][grid_x] = 0
            self.history.add_state(self.state.grid_data)

    def handle_mouse_motion(self, event, ctrl):
        x, y = event.pos
        grid_x, grid_y = x // CELL_SIZE, (y - TOOLBAR_HEIGHT) // CELL_SIZE
        
        in_grid = (TOOLBAR_HEIGHT <= y < (self.state.grid_height * CELL_SIZE + TOOLBAR_HEIGHT) and
                   0 <= x < self.state.grid_width * CELL_SIZE)

        if self.state.is_selecting and in_grid:
            self.state.selection_end = (grid_x, grid_y)
        elif (event.buttons[0] or event.buttons[2]) and not ctrl and in_grid:
            if event.buttons[0]: 
                self.state.grid_data[grid_y][grid_x] = self.state.selected_color_index
            elif event.buttons[2]: 
                self.state.grid_data[grid_y][grid_x] = 0
            self.history.add_state(self.state.grid_data)