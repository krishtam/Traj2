import pygame
import sys
import os
import numpy as np

# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from core.config import WorldConfig
from core.assets import AssetManager
from ui.menu import MenuRenderer
from ui.renderer import SurgeonRenderer, TraderRenderer
from careers.surgeon import SurgeonCareer
from careers.trader import TraderCareer

class TrajectoryGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Trajectory")
        self.clock = pygame.time.Clock()
        self.assets = AssetManager()
        self.menu_renderer = MenuRenderer()
        self.state = "MENU"
        self.career = None
        self.career_renderer = None
        self.seed = 42

    def start_career(self, career_name):
        self.seed = pygame.time.get_ticks()
        if career_name == "Cardiac Surgeon":
            self.config = WorldConfig(self.seed, "surgeon")
            self.career = SurgeonCareer(self.config)
            self.career_renderer = SurgeonRenderer()
            self.state = "SURGEON"
            self.career.start_day()
        elif career_name == "Day Trader":
            self.config = WorldConfig(self.seed, "trader")
            self.career = TraderCareer(self.config)
            self.career_renderer = TraderRenderer()
            self.state = "TRADER"
            self.career.start_day()

    def run(self):
        while True:
            dt = self.clock.tick(60)
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.state == "MENU":
                        chosen = self.menu_renderer.get_career_at_pos(event.pos)
                        if chosen:
                            self.start_career(chosen)
                if event.type == pygame.KEYDOWN:
                    if self.state in ["SURGEON", "TRADER"]:
                        if event.key == pygame.K_a:
                            self.career.resolve_challenge("A")
                        elif event.key == pygame.K_b:
                            self.career.resolve_challenge("B")
                        elif event.key == pygame.K_c:
                            self.career.resolve_challenge("C")

                        if self.career.is_finished():
                            self.state = "MENU"
                        else:
                            # Record current reputation in history before starting next day if not already there
                            if not self.career.history or self.career.history[-1].get("day") != self.career.day - 1:
                                self.career.history.append({"day": self.career.day-1, "reputation": self.career.hospital_reputation})
                            else:
                                self.career.history[-1]["reputation"] = self.career.hospital_reputation
                            self.career.start_day()

            self.draw()
            pygame.display.flip()

    def draw(self):
        if self.state == "MENU":
            self.menu_renderer.draw_menu(self.screen)
        elif self.state == "SURGEON":
            self.screen.fill(self.career_renderer.colors["bg"])
            # Left Panel: Metrics
            self.career_renderer.draw_panel(self.screen, pygame.Rect(10, 70, 200, 580))
            self.career_renderer.draw_text(self.screen, "REPUTATION TREND", (105, 100), self.career_renderer.font_bold, center=True)
            self.career_renderer.draw_reputation_chart(self.screen, pygame.Rect(15, 130, 190, 150), self.career.history)
            self.career_renderer.draw_text(self.screen, "SUCCESS RATE", (105, 300), self.career_renderer.font_bold, center=True)
            self.career_renderer.draw_text(self.screen, f"{int(self.career.hospital_reputation)}%", (105, 330), self.career_renderer.font_large, center=True)

            # Main Panel
            self.career_renderer.draw_panel(self.screen, pygame.Rect(220, 70, 840, 580), color=self.career_renderer.colors["teal"])
            self.career_renderer.draw_patient_silhouette(self.screen, pygame.Rect(220, 70, 840, 400), self.assets)
            self.career_renderer.draw_ecg(self.screen, pygame.Rect(230, 500, 820, 140), self.career.vitals["HR"])
            self.career_renderer.draw_vitals(self.screen, 240, 100, self.career.vitals)

            # Right Panel: Team
            self.career_renderer.draw_panel(self.screen, pygame.Rect(1070, 70, 200, 580))
            self.career_renderer.draw_team(self.screen, pygame.Rect(1070, 70, 200, 580), self.career.team, self.assets)

            # Top bar
            self.career_renderer.draw_panel(self.screen, pygame.Rect(0, 0, 1280, 60), color=self.career_renderer.colors["accent"], border_radius=0)
            self.career_renderer.draw_text(self.screen, f"DR. MARTINEZ | CARDIAC SURGERY | DAY {self.career.day} / 5", (640, 30), self.career_renderer.font_bold, (255, 255, 255), center=True)

            # Narrative & Challenge
            challenge = self.career.get_current_challenge()
            if challenge:
                box_rect = pygame.Rect(250, 360, 780, 130)
                self.career_renderer.draw_panel(self.screen, box_rect, color=(255, 255, 255, 220))
                self.career_renderer.draw_text(self.screen, challenge["text"], (box_rect.centerx, box_rect.top + 15), self.career_renderer.font_bold, center=True)
                self.career_renderer.draw_text(self.screen, f"A: {challenge['options']['A']}", (box_rect.left + 20, box_rect.top + 45))
                self.career_renderer.draw_text(self.screen, f"B: {challenge['options']['B']}", (box_rect.left + 20, box_rect.top + 70))
                self.career_renderer.draw_text(self.screen, f"C: {challenge['options']['C']}", (box_rect.left + 20, box_rect.top + 95))

        elif self.state == "TRADER":
            self.screen.fill(self.career_renderer.colors["bg"])
            # Left Panel: Market Depth
            self.career_renderer.draw_order_book(self.screen, pygame.Rect(10, 70, 200, 580), {
                "bids": [{"price": 487.20 - i*0.05, "size": 1000 + i*200} for i in range(20)],
                "asks": [{"price": 487.25 + i*0.05, "size": 1000 + i*200} for i in range(20)]
            }, self.assets)

            # Main Panel: Charts
            chart_surf = self.career_renderer.render_charts(self.career.current_prices, self.career.sectors)
            self.screen.blit(chart_surf, (220, 70))

            # Right Panel: Market Agents
            self.career_renderer.draw_panel(self.screen, pygame.Rect(1070, 70, 200, 580))
            self.career_renderer.draw_market_agents(self.screen, pygame.Rect(1070, 70, 200, 580), self.assets)

            # Ticker Tape
            tickers = [{"symbol": "AAPL", "change": 1.2}, {"symbol": "TSLA", "change": -0.8}, {"symbol": "GOOGL", "change": 0.5}, {"symbol": "MSFT", "change": 0.3}]
            self.career_renderer.draw_ticker(self.screen, pygame.Rect(0, 680, 1280, 40), tickers)

            # Top bar
            self.career_renderer.draw_panel(self.screen, pygame.Rect(0, 0, 1280, 60), color=self.career_renderer.colors["financial_blue"], border_radius=0)
            self.career_renderer.draw_text(self.screen, f"MARTINEZ TRADING | PORTFOLIO: ${self.career.portfolio_value:,.0f} | DAY {self.career.day}", (640, 30), self.career_renderer.font_bold, (255, 255, 255), center=True)

            # Challenge
            challenge = self.career.get_current_challenge()
            if challenge:
                box_rect = pygame.Rect(250, 480, 780, 130)
                self.career_renderer.draw_panel(self.screen, box_rect)
                self.career_renderer.draw_text(self.screen, challenge["text"], (box_rect.centerx, box_rect.top + 15), self.career_renderer.font_bold, center=True)
                self.career_renderer.draw_text(self.screen, f"A: {challenge['options']['A']}", (box_rect.left + 20, box_rect.top + 45))
                self.career_renderer.draw_text(self.screen, f"B: {challenge['options']['B']}", (box_rect.left + 20, box_rect.top + 70))
                self.career_renderer.draw_text(self.screen, f"C: {challenge['options']['C']}", (box_rect.left + 20, box_rect.top + 95))

if __name__ == "__main__":
    game = TrajectoryGame()
    game.run()
