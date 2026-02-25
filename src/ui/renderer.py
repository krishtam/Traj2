import pygame
import math
import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_agg import FigureCanvasAgg
import numpy as np

class BaseRenderer:
    def __init__(self, width=1280, height=720):
        self.width = width
        self.height = height
        self.colors = {
            "bg": (232, 238, 242),
            "panel": (255, 255, 255),
            "text": (28, 40, 51),
            "accent": (46, 80, 144),
            "green": (40, 167, 69),
            "yellow": (255, 193, 7),
            "red": (220, 53, 69),
            "blue": (0, 123, 255),
            "teal": (197, 227, 232),
            "dark_bg": (10, 14, 20),
            "financial_blue": (28, 40, 51)
        }
        if not pygame.font.get_init():
            pygame.font.init()

        font_path = "assets/fonts/Inter-Regular.ttf"
        loaded = False
        if os.path.exists(font_path):
            try:
                self.font_main = pygame.font.Font(font_path, 14)
                self.font_bold = pygame.font.Font(font_path, 18)
                self.font_large = pygame.font.Font(font_path, 28)
                loaded = True
            except Exception as e:
                print(f"Failed to load font from {font_path}: {e}")

        if not loaded:
            self.load_sys_fonts()

    def load_sys_fonts(self):
        for font_name in ["liberationsans", "dejavusans", "arial", "freesans"]:
            try:
                self.font_main = pygame.font.SysFont(font_name, 14)
                self.font_bold = pygame.font.SysFont(font_name, 18, bold=True)
                self.font_large = pygame.font.SysFont(font_name, 28, bold=True)
                return
            except:
                continue
        self.font_main = pygame.font.SysFont(None, 14)
        self.font_bold = pygame.font.SysFont(None, 18)
        self.font_large = pygame.font.SysFont(None, 28)

    def draw_panel(self, surface, rect, color=None, border_radius=8):
        if color is None:
            color = self.colors["panel"]
        pygame.draw.rect(surface, color, rect, border_radius=border_radius)
        pygame.draw.rect(surface, (200, 200, 200), rect, width=1, border_radius=border_radius)

    def draw_text(self, surface, text, pos, font=None, color=None, center=False):
        if font is None:
            font = self.font_main
        if color is None:
            color = self.colors["text"]
        try:
            surf = font.render(str(text), True, color)
            rect = surf.get_rect()
            if center:
                rect.center = pos
            else:
                rect.topleft = pos
            surface.blit(surf, rect)
        except:
            pass

    def matplotlib_to_surface(self, fig):
        canvas = FigureCanvasAgg(fig)
        canvas.draw()
        rgba_buffer = canvas.buffer_rgba()
        size = canvas.get_width_height()
        return pygame.image.frombuffer(rgba_buffer, size, "RGBA")

class SurgeonRenderer(BaseRenderer):
    def __init__(self, width=1280, height=720):
        super().__init__(width, height)
        self.ecg_points = []
        self.ecg_timer = 0

    def draw_reputation_chart(self, surface, rect, history):
        if not history:
            self.draw_text(surface, "No data yet", rect.center, center=True)
            return
        fig, ax = plt.subplots(figsize=(2, 1.5), facecolor='white')
        ax.set_facecolor('white')
        reps = [h.get("reputation", 70) for h in history]
        accent_norm = tuple(c/255 for c in self.colors["accent"])
        ax.plot(reps, color=accent_norm)
        ax.set_axis_off()
        plt.tight_layout()
        chart_surf = self.matplotlib_to_surface(fig)
        surface.blit(chart_surf, rect)
        plt.close(fig)

    def draw_patient_silhouette(self, surface, rect, assets=None):
        center_x = rect.centerx
        center_y = rect.centery
        pygame.draw.circle(surface, (180, 180, 180), (center_x, center_y - 120), 40)
        pygame.draw.ellipse(surface, (180, 180, 180), (center_x - 60, center_y - 80, 120, 200))
        if assets:
            heart = assets.get_asset("surgeon", "heart_icon")
            if heart:
                h_rect = heart.get_rect(center=(center_x - 20, center_y - 20))
                surface.blit(heart, h_rect)
            stethoscope = assets.get_asset("surgeon", "stethoscope")
            if stethoscope: surface.blit(stethoscope, (rect.left + 50, rect.top + 50))
            chart = assets.get_asset("surgeon", "medical_chart")
            if chart: surface.blit(chart, (rect.right - 100, rect.top + 50))
            lamp = assets.get_asset("surgeon", "surgical_lamp")
            if lamp: surface.blit(lamp, (rect.centerx - 128, rect.top + 10))
        pulse = (math.sin(pygame.time.get_ticks() * 0.01) + 1) / 2
        heart_color = (255, 50, 50, 150)
        pygame.draw.circle(surface, heart_color, (center_x - 20, center_y - 20), 15 + int(5 * pulse))

    def draw_team(self, surface, rect, team, assets):
        y = rect.top + 20
        for member in team:
            portrait_name = {"Anesthesiologist": "portrait_anesthesiologist_f", "Resident": "portrait_resident_f", "Nurse": "portrait_nurse_m"}.get(member.role, "portrait_resident_f")
            portrait = assets.get_asset("surgeon", portrait_name)
            if portrait:
                p_scaled = pygame.transform.scale(portrait, (70, 70))
                surface.blit(p_scaled, (rect.left + (rect.width - 70) // 2, y))
            self.draw_text(surface, member.name, (rect.centerx, y + 80), self.font_main, center=True)
            self.draw_text(surface, member.role, (rect.centerx, y + 95), self.font_main, color=(100, 100, 100), center=True)
            mood_colors = {"Happy": self.colors["green"], "Neutral": self.colors["blue"], "Stressed": self.colors["yellow"], "Angry": self.colors["red"]}
            mood_color = mood_colors.get(member.mood_chain.current_state, self.colors["blue"])
            pygame.draw.rect(surface, (230, 230, 230), (rect.left + 30, y + 115, 140, 6))
            pygame.draw.rect(surface, mood_color, (rect.left + 30, y + 115, 35 * (4 - member.mood_chain.current_state_idx), 6))
            y += 140

    def draw_ecg(self, surface, rect, bpm):
        self.draw_panel(surface, rect, color=(10, 20, 10))
        self.ecg_timer += 1
        period = 3600 / bpm
        t = self.ecg_timer % period
        y = rect.centery
        if t < period * 0.1: y -= math.sin(math.pi * t / (period * 0.1)) * 5
        elif period * 0.2 < t < period * 0.25:
            dt = t - period * 0.2
            if dt < period * 0.01: y += dt * 500 / (period * 0.01)
            elif dt < period * 0.03: y -= (dt - period * 0.01) * 1000 / (period * 0.02) - 5
            else: y += (dt - period * 0.03) * 500 / (period * 0.02) - 25
        elif period * 0.4 < t < period * 0.6: y -= math.sin(math.pi * (t - period * 0.4) / (period * 0.2)) * 8
        self.ecg_points.append((rect.right, y))
        new_points = []
        for px, py_val in self.ecg_points: new_points.append((px - 2, py_val))
        self.ecg_points = [p for p in new_points if p[0] > rect.left]
        if len(self.ecg_points) > 1:
            valid_points = [p for p in self.ecg_points if rect.collidepoint(p)]
            if len(valid_points) > 1: pygame.draw.lines(surface, (50, 255, 50), False, valid_points, 2)

    def draw_vitals(self, surface, x, y, vitals):
        hr_color = self.colors["red"] if vitals.get("HR", 70) > 100 or vitals.get("HR", 70) < 50 else self.colors["green"]
        bp_color = self.colors["yellow"] if vitals.get("BP_sys", 120) < 100 else self.colors["green"]
        o2_color = self.colors["yellow"] if vitals.get("O2", 98) < 95 else self.colors["green"]
        self.draw_text(surface, f"HR: {vitals.get('HR', 70)} bpm", (x, y), self.font_bold, hr_color)
        self.draw_text(surface, f"BP: {vitals.get('BP_sys', 120)}/{vitals.get('BP_dia', 80)}", (x, y + 25), self.font_bold, bp_color)
        self.draw_text(surface, f"O2: {vitals.get('O2', 98)}%", (x, y + 50), self.font_bold, o2_color)

class TraderRenderer(BaseRenderer):
    def __init__(self, width=1280, height=720):
        super().__init__(width, height)
        self.ticker_pos = 1280
        self.cached_chart = None
        self.last_chart_data = None

    def draw_market_agents(self, surface, rect, assets):
        y = rect.top + 20
        agents = [("The Whale", "agent_whale_icon"), ("The Algorithm", "agent_algorithm_icon"), ("The Fed", "agent_fed_icon"), ("The Analyst", "agent_analyst_icon")]
        for name, icon_name in agents:
            icon = assets.get_asset("trader", icon_name)
            if icon:
                icon_scaled = pygame.transform.scale(icon, (60, 60))
                surface.blit(icon_scaled, (rect.left + (rect.width - 60) // 2, y))
            self.draw_text(surface, name, (rect.centerx, y + 70), self.font_bold, center=True)
            y += 120

    def draw_order_book(self, surface, rect, data, assets=None):
        self.draw_panel(surface, rect, color=self.colors["dark_bg"])
        self.draw_text(surface, "BID", (rect.left + 20, rect.top + 5), self.font_bold, (200, 200, 200))
        self.draw_text(surface, "ASK", (rect.right - 50, rect.top + 5), self.font_bold, (200, 200, 200))
        if assets:
            monitor = assets.get_asset("trader", "trading_monitor")
            if monitor:
                m_scaled = pygame.transform.scale(monitor, (40, 40))
                surface.blit(m_scaled, (rect.centerx - 20, rect.top + 5))
        y = rect.top + 30
        for bid, ask in zip(data["bids"][:10], data["asks"][:10]):
            bid_w = int(bid["size"] * 50 / 5000)
            pygame.draw.rect(surface, (0, 80, 0), (rect.left + 80 - bid_w, y, bid_w, 15))
            self.draw_text(surface, f"{bid['price']:.2f}", (rect.left + 5, y), self.font_main, self.colors["green"])
            ask_w = int(ask["size"] * 50 / 5000)
            pygame.draw.rect(surface, (80, 0, 0), (rect.right - 80, y, ask_w, 15))
            self.draw_text(surface, f"{ask['price']:.2f}", (rect.right - 45, y), self.font_main, self.colors["red"])
            y += 18

    def draw_ticker(self, surface, rect, tickers):
        self.draw_panel(surface, rect, color=(20, 20, 20), border_radius=0)
        full_text = " | ".join([f"{t['symbol']} {t['change']:+.2f}%" for t in tickers])
        self.ticker_pos -= 2
        if self.ticker_pos < -1000: self.ticker_pos = 1280
        self.draw_text(surface, full_text, (self.ticker_pos, rect.top + 10), self.font_bold, (255, 255, 255))

    def render_charts(self, prices, sectors):
        current_data = (tuple(prices), tuple(sectors.values()))
        if self.cached_chart and self.last_chart_data == current_data: return self.cached_chart
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4), facecolor='#0A0E14')
        ax1.set_facecolor('#0A0E14'); ax1.plot(prices, color='#00FF00'); ax1.set_title("Portfolio Performance", color='white'); ax1.tick_params(colors='white')
        ax2.set_facecolor('#0A0E14'); ax2.pie(sectors.values(), labels=sectors.keys(), autopct='%1.1f%%', textprops={'color':"w"}); ax2.set_title("Sector Allocation", color='white')
        plt.tight_layout()
        self.cached_chart = self.matplotlib_to_surface(fig); self.last_chart_data = current_data
        plt.close(fig)
        return self.cached_chart
