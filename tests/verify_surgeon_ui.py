import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

import pygame
from ui.renderer import SurgeonRenderer
from core.assets import AssetManager
from ml.agents import TeamMember

def verify_ui():
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    pygame.display.set_mode((1280, 720))
    screen = pygame.Surface((1280, 720))
    renderer = SurgeonRenderer()
    assets = AssetManager()

    screen.fill(renderer.colors["bg"])

    # Draw panels
    renderer.draw_panel(screen, pygame.Rect(10, 70, 200, 580)) # Metrics
    renderer.draw_panel(screen, pygame.Rect(220, 70, 840, 580), color=renderer.colors["teal"]) # Main
    renderer.draw_panel(screen, pygame.Rect(1070, 70, 200, 580)) # Team

    # Metrics
    renderer.draw_text(screen, "REPUTATION TREND", (110, 100), renderer.font_bold, center=True)
    history = [{"reputation": 70}, {"reputation": 75}, {"reputation": 80}]
    renderer.draw_reputation_chart(screen, pygame.Rect(15, 130, 190, 150), history)

    # Draw silhouette with assets
    renderer.draw_patient_silhouette(screen, pygame.Rect(220, 70, 840, 400), assets)

    # Draw Team
    team = [
        TeamMember("Dr. Sarah Kim", "Anesthesiologist", "authority"),
        TeamMember("Dr. Alex Patel", "Resident", "dependency"),
        TeamMember("Nurse James", "Nurse", "gatekeeper")
    ]
    renderer.draw_team(screen, pygame.Rect(1070, 70, 200, 580), team, assets)

    # Draw ECG
    for _ in range(100):
        renderer.draw_ecg(screen, pygame.Rect(230, 500, 820, 140), 75)

    # Draw Vitals
    vitals = {"HR": 142, "BP_sys": 95, "BP_dia": 60, "O2": 94}
    renderer.draw_vitals(screen, 240, 100, vitals)

    # Top bar
    renderer.draw_panel(screen, pygame.Rect(0, 0, 1280, 60), color=renderer.colors["accent"], border_radius=0)
    renderer.draw_text(screen, "DR. MARTINEZ | CARDIAC SURGERY DEPT | DAY 3 / 5", (640, 30), renderer.font_bold, (255, 255, 255), center=True)

    pygame.image.save(screen, "surgeon_ui_verification.png")
    print("Screenshot saved to surgeon_ui_verification.png")

if __name__ == "__main__":
    try:
        verify_ui()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
