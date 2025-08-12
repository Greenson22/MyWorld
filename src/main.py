# main.py (Versi Diperbarui dengan Pengaturan Indikator)

import pygame
from config.game_config import SCREEN_WIDTH, SCREEN_HEIGHT, CAMERA_SPEED, WORLD_WIDTH, WORLD_HEIGHT
from world_generator import generate_world
from renderer import draw_world, draw_ui
from camera import Camera
from terminal import Terminal

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulasi Dunia | Tekan '~' untuk membuka terminal")
    clock = pygame.time.Clock()
    info_font = pygame.font.SysFont(None, 24)

    world_map = generate_world()
    animals = []
    camera = Camera(WORLD_WIDTH, WORLD_HEIGHT)
    
    # --- BARU: Pengaturan global untuk game ---
    game_settings = {
        "show_indicators": False 
    }
    # ----------------------------------------
    
    terminal = Terminal(info_font, game_settings)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # --- DIUBAH: Teruskan game_settings ke terminal ---
            if terminal.is_active:
                terminal.handle_event(event, world_map, animals, camera)
            else:
                # ... (event handling lainnya tidak berubah) ...
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 4: camera.zoom_in()
                    elif event.button == 5: camera.zoom_out()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE: running = False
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
        
        # --- DIUBAH: Teruskan status indikator ke fungsi draw ---
        for animal in animals:
            animal.draw(screen, camera, game_settings["show_indicators"])
        # ----------------------------------------------------

        draw_ui(screen, camera, info_font)
        terminal.draw(screen)
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()