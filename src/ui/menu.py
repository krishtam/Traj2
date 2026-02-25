import pygame
import sys
import os

# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from ui.renderer import BaseRenderer

class MenuRenderer(BaseRenderer):
    def __init__(self, width=1280, height=720):
        super().__init__(width, height)
        self.careers = [
            "Cardiac Surgeon", "Day Trader", "Chemical Engineer", "Architect",
            "Pilot", "Farmer", "Chef", "Lawyer", "Teacher", "Musician",
            "Athlete", "Journalist", "Politician", "Scientist", "Artist",
            "Detective", "Astronaut", "Firefighter", "Software Engineer"
        ]

    def draw_menu(self, surface):
        surface.fill(self.colors["bg"])
        self.draw_text(surface, "TRAJECTORY", (640, 50), self.font_large, self.colors["accent"], center=True)
        self.draw_text(surface, "Choose Your Path", (640, 100), self.font_bold, self.colors["text"], center=True)

        cols = 5
        card_w = 220
        card_h = 110
        spacing = 20
        start_x = (self.width - (cols * card_w + (cols-1) * spacing)) // 2
        start_y = 150

        for i, career in enumerate(self.careers):
            c = i % cols
            r = i // cols
            rect = pygame.Rect(start_x + c * (card_w + spacing), start_y + r * (card_h + spacing), card_w, card_h)

            is_active = career in ["Cardiac Surgeon", "Day Trader"]
            color = self.colors["panel"] if is_active else (220, 220, 220)
            self.draw_panel(surface, rect, color=color)

            text_color = self.colors["text"] if is_active else (150, 150, 150)
            self.draw_text(surface, career, rect.center, self.font_main, text_color, center=True)

            if not is_active:
                self.draw_text(surface, "Coming Soon", (rect.centerx, rect.bottom - 15), self.font_main, (180, 0, 0), center=True)

    def get_career_at_pos(self, pos):
        cols = 5
        card_w = 220
        card_h = 110
        spacing = 20
        start_x = (self.width - (cols * card_w + (cols-1) * spacing)) // 2
        start_y = 150

        for i, career in enumerate(self.careers):
            c = i % cols
            r = i // cols
            rect = pygame.Rect(start_x + c * (card_w + spacing), start_y + r * (card_h + spacing), card_w, card_h)
            if rect.collidepoint(pos):
                if career in ["Cardiac Surgeon", "Day Trader"]:
                    return career
        return None
