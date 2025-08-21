# main.py (Hanya bagian yang diubah)

import pygame
from config.game_config import SCREEN_WIDTH, SCREEN_HEIGHT, CAMERA_SPEED, WORLD_WIDTH, WORLD_HEIGHT
from world_generator import generate_world
from renderer import draw_world, draw_ui
from camera import Camera
from terminal import Terminal
from ui_elements import AnimalInfoBox # <-- Impor baru

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulasi Dunia | Tekan '~' untuk membuka terminal")
    clock = pygame.time.Clock()
    info_font = pygame.font.SysFont(None, 24)

    world_map = generate_world()
    animals = []
    camera = Camera(WORLD_WIDTH, WORLD_HEIGHT)
    
    game_settings = {
        "show_indicators": False 
    }
    
    terminal = Terminal(info_font, game_settings)
    
    info_box = None # <-- Variabel baru untuk menyimpan instance info box

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Sekarang memanggil handle_event dari instance terminal
            if terminal.is_active:
                terminal.handle_event(terminal, event, world_map, animals, camera)
            else:
                # --- BLOK EVENT BARU UNTUK KLIK MOUSE ---
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 3:  # Tombol kanan mouse
                        info_box = None  # Tutup info box yang ada
                        mouse_pos = pygame.mouse.get_pos()
                        # Cek dari hewan yang paling atas (terakhir digambar)
                        for animal in reversed(animals):
                            animal_rect = animal.get_screen_rect(camera)
                            if animal_rect and animal_rect.collidepoint(mouse_pos):
                                info_box = AnimalInfoBox(animal, info_font)
                                break  # Hentikan setelah menemukan satu hewan
                    
                    elif event.button == 1: # Tombol kiri mouse juga akan menutup info box
                        info_box = None

                    elif event.button == 4: camera.zoom_in()
                    elif event.button == 5: camera.zoom_out()
                
                if event.type == pygame.KEYDOWN:
                    # --- Logika Escape diubah untuk menutup info box terlebih dahulu ---
                    if event.key == pygame.K_ESCAPE: 
                        if info_box:
                            info_box = None
                        else:
                            running = False
                    if event.key == pygame.K_BACKQUOTE: terminal.toggle()
                    if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS: camera.zoom_in()
                    if event.key == pygame.K_MINUS: camera.zoom_out()


        if not terminal.is_active:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]: camera.move(-CAMERA_SPEED, 0)
            if keys[pygame.K_RIGHT]: camera.move(CAMERA_SPEED, 0)
            if keys[pygame.K_UP]: camera.move(0, -CAMERA_SPEED)
            if keys[pygame.K_DOWN]: camera.move(0, CAMERA_SPEED)
            
        for animal in animals:
            animal.update(world_map, animals)
        
        animals = [animal for animal in animals if animal.is_alive]
            
        screen.fill((0,0,0))
        
        draw_world(screen, world_map, camera)
        
        for animal in animals:
            animal.draw(screen, camera, game_settings["show_indicators"])

        draw_ui(screen, camera, info_font)
        
        terminal.draw(terminal, screen)
        
        # --- BLOK BARU UNTUK MENGGAMBAR INFO BOX ---
        if info_box:
            # Jika hewan mati saat info box aktif, tutup box
            if not info_box.animal.is_alive:
                info_box = None
            else:
                info_box.draw(screen)
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()