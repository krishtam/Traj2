import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

import pygame
from core.config import WorldConfig
from careers.surgeon import SurgeonCareer
from careers.trader import TraderCareer

def test_surgeon_playthrough():
    print("Testing Surgeon Playthrough...")
    config = WorldConfig(42, "surgeon")
    career = SurgeonCareer(config)
    while not career.is_finished():
        career.start_day()
        challenge = career.get_current_challenge()
        result = career.resolve_challenge("A")
        print(f"  Day {career.day-1}: {challenge['type']} -> {result['success']}")
    print("Surgeon Playthrough Success!")

def test_trader_playthrough():
    print("Testing Trader Playthrough...")
    config = WorldConfig(42, "trader")
    career = TraderCareer(config)
    while not career.is_finished():
        career.start_day()
        challenge = career.get_current_challenge()
        result = career.resolve_challenge("A")
        print(f"  Day {career.day-1}: {challenge['type']} -> Portfolio: ${career.portfolio_value:,.0f}")
    print("Trader Playthrough Success!")

if __name__ == "__main__":
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    try:
        test_surgeon_playthrough()
        test_trader_playthrough()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
