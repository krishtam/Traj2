import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

import pygame
import numpy as np
from ui.renderer import TraderRenderer
from core.assets import AssetManager

def verify_ui():
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    pygame.display.set_mode((1280, 720))
    screen = pygame.Surface((1280, 720))
    renderer = TraderRenderer()
    assets = AssetManager()

    screen.fill(renderer.colors["bg"])

    # Top bar
    renderer.draw_panel(screen, pygame.Rect(0, 0, 1280, 60), color=renderer.colors["financial_blue"], border_radius=0)
    renderer.draw_text(screen, "MARTINEZ TRADING | PORTFOLIO: $487,340 | MARKET OPEN", (640, 30), renderer.font_bold, (255, 255, 255), center=True)

    # Left Panel: Order book
    order_data = {
        "bids": [{"price": 487.20 - i*0.05, "size": 1000 + i*200} for i in range(20)],
        "asks": [{"price": 487.25 + i*0.05, "size": 1000 + i*200} for i in range(20)]
    }
    renderer.draw_order_book(screen, pygame.Rect(10, 70, 200, 580), order_data, assets)

    # Main Panel: Charts
    prices = np.random.randn(100).cumsum() + 100
    sectors = {"Tech": 40, "Finance": 25, "Healthcare": 20, "Energy": 15}
    chart_surf = renderer.render_charts(prices, sectors)
    screen.blit(chart_surf, (220, 70))

    # Right Panel: Market Agents
    renderer.draw_panel(screen, pygame.Rect(1070, 70, 200, 580))
    renderer.draw_market_agents(screen, pygame.Rect(1070, 70, 200, 580), assets)

    # Ticker
    tickers = [
        {"symbol": "AAPL", "change": 1.2},
        {"symbol": "TSLA", "change": -0.8},
        {"symbol": "GOOGL", "change": 0.5}
    ]
    renderer.draw_ticker(screen, pygame.Rect(0, 680, 1280, 40), tickers)

    pygame.image.save(screen, "trader_ui_verification.png")
    print("Screenshot saved to trader_ui_verification.png")

if __name__ == "__main__":
    try:
        verify_ui()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
