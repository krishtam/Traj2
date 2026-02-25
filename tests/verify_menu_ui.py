import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

import pygame
from ui.menu import MenuRenderer

def verify_ui():
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    screen = pygame.Surface((1280, 720))
    renderer = MenuRenderer()

    renderer.draw_menu(screen)

    pygame.image.save(screen, "menu_ui_verification.png")
    print("Screenshot saved to menu_ui_verification.png")

if __name__ == "__main__":
    try:
        verify_ui()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
