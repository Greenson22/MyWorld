# src/sprite_editor.py

import sys
import os

# Menambahkan direktori root proyek ke path agar impor berfungsi
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.sprite_editor import run_editor

if __name__ == "__main__":
    run_editor()