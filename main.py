# main.py (Versi Diperbarui)

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CAMERA_SPEED, WORLD_WIDTH, WORLD_HEIGHT
from world_generator import generate_world
from renderer import draw_world
from camera import Camera # <<< Impor kelas Camera

def main():
    """Fungsi utama dan game loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulasi Dunia | Pan: Arrow Keys, Zoom: Mouse Wheel")
    clock = pygame.time.Clock()

    print("Menghasilkan dunia...")
    world_map = generate_world()
    print("Dunia berhasil dibuat!")

    # Buat objek kamera
    camera = Camera(WORLD_WIDTH, WORLD_HEIGHT)

    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Zoom dengan Roda Mouse
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4: # Scroll Up
                    camera.zoom_in()
                elif event.button == 5: # Scroll Down
                    camera.zoom_out()
            # Kontrol keyboard
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                # Zoom dengan tombol +/-
                if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                    camera.zoom_in()
                if event.key == pygame.K_MINUS:
                    camera.zoom_out()

        # Cek tombol yang sedang ditekan untuk pergerakan kamera (panning)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            camera.move(-CAMERA_SPEED, 0)
        if keys[pygame.K_RIGHT]:
            camera.move(CAMERA_SPEED, 0)
        if keys[pygame.K_UP]:
            camera.move(0, -CAMERA_SPEED)
        if keys[pygame.K_DOWN]:
            camera.move(0, CAMERA_SPEED)
            
        # Proses menggambar
        screen.fill((0,0,0)) # Latar belakang hitam
        draw_world(screen, world_map, camera) # << Kirim objek kamera ke renderer
        pygame.display.flip()
        
        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()