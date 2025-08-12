# main.py (Versi Diperbarui dengan Terminal)

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CAMERA_SPEED, WORLD_WIDTH, WORLD_HEIGHT
from world_generator import generate_world
from renderer import draw_world, draw_animals, draw_ui 
from camera import Camera
from terminal import Terminal # --- Impor Terminal ---

def main():
    """Fungsi utama dan game loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulasi Dunia | Tekan 'T' untuk membuka terminal")
    clock = pygame.time.Clock()
    
    info_font = pygame.font.SysFont(None, 24)

    print("Menghasilkan dunia...")
    world_map = generate_world()
    print("Dunia berhasil dibuat!")

    animals = []
    camera = Camera(WORLD_WIDTH, WORLD_HEIGHT)
    # --- Buat objek Terminal ---
    terminal = Terminal(info_font)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # --- Kirim event ke terminal JIKA aktif ---
            if terminal.is_active:
                terminal.handle_event(event, world_map, animals)
            
            # Hanya proses input game jika terminal TIDAK aktif
            else:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 4: camera.zoom_in()
                    elif event.button == 5: camera.zoom_out()
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE: running = False
                    # --- Tombol 'T' untuk toggle terminal ---
                    if event.key == pygame.K_t:
                        terminal.toggle()
                    if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS: camera.zoom_in()
                    if event.key == pygame.K_MINUS: camera.zoom_out()

        # Hanya gerakkan kamera jika terminal TIDAK aktif
        if not terminal.is_active:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]: camera.move(-CAMERA_SPEED, 0)
            if keys[pygame.K_RIGHT]: camera.move(CAMERA_SPEED, 0)
            if keys[pygame.K_UP]: camera.move(0, -CAMERA_SPEED)
            if keys[pygame.K_DOWN]: camera.move(0, CAMERA_SPEED)
            
        # Update logika hewan (tetap berjalan)
        for animal in animals:
            animal.move(world_map)
            
        # --- Proses Menggambar ---
        screen.fill((0,0,0))
        
        # 1. Gambar dunia dan hewan
        draw_world(screen, world_map, camera)
        draw_animals(screen, animals, camera, info_font)
        
        # 2. Gambar UI (koordinat, dll)
        draw_ui(screen, camera, info_font)
        
        # 3. Gambar Terminal di atas segalanya JIKA aktif
        terminal.draw(screen)
        
        # 4. Update tampilan
        pygame.display.flip()
        
        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()