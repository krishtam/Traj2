import sys
import os
# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from core.config import WorldConfig
from careers.trader import TraderCareer

def test_trader_career():
    config = WorldConfig(58821, "trader")
    career = TraderCareer(config)

    while not career.is_finished():
        print(f"--- Day {career.day} ---")
        narrative = career.start_day()
        print(f"Narrative: {narrative}")
        challenge = career.get_current_challenge()
        print(f"Challenge: {challenge['type']}")

        # Pick option B
        result = career.resolve_challenge("B")
        print(f"Result: {result}")
        print(f"Portfolio Value: ${career.portfolio_value:,.2f}")

    print("Trader career loop finished successfully!")

if __name__ == "__main__":
    try:
        test_trader_career()
    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.exit(1)
