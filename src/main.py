# main.py (Versi Diperbarui)

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CAMERA_SPEED, WORLD_WIDTH, WORLD_HEIGHT
from world_generator import generate_world
# --- Impor fungsi draw_ui ---
from renderer import draw_world, draw_ui 
from camera import Camera

def main():
    """Fungsi utama dan game loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulasi Dunia | Pan: Arrow Keys, Zoom: Mouse Wheel")
    clock = pygame.time.Clock()
    
    # --- Buat objek font untuk UI ---
    info_font = pygame.font.SysFont(None, 24)

    print("Menghasilkan dunia...")
    world_map = generate_world()
    print("Dunia berhasil dibuat!")

    camera = Camera(WORLD_WIDTH, WORLD_HEIGHT)

    running = True
    while running:
        # Event handling (tidak ada perubahan di bagian ini)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4: camera.zoom_in()
                elif event.button == 5: camera.zoom_out()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: running = False
                if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS: camera.zoom_in()
                if event.key == pygame.K_MINUS: camera.zoom_out()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]: camera.move(-CAMERA_SPEED, 0)
        if keys[pygame.K_RIGHT]: camera.move(CAMERA_SPEED, 0)
        if keys[pygame.K_UP]: camera.move(0, -CAMERA_SPEED)
        if keys[pygame.K_DOWN]: camera.move(0, CAMERA_SPEED)
            
        # Proses menggambar
        screen.fill((0,0,0))
        
        # 1. Gambar dunia
        draw_world(screen, world_map, camera)
        
        # 2. Gambar UI di atas dunia
        draw_ui(screen, camera, info_font)
        
        # 3. Update tampilan
        pygame.display.flip()
        
        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()