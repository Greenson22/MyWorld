# main.py

import pygame
# Impor fungsi dan variabel yang dibutuhkan dari file lain
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from world_generator import generate_world
from renderer import draw_world

def main():
    """Fungsi utama dan game loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulasi Dunia Prosedural (Modular)")
    clock = pygame.time.Clock()

    print("Menghasilkan dunia...")
    world_map = generate_world()
    print("Dunia berhasil dibuat!")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False

        # Proses menggambar
        draw_world(screen, world_map)
        pygame.display.flip()
        
        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()