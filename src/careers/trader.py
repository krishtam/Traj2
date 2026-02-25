import pickle
import numpy as np
import sys
import os

# Add 'src' to sys.path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from ml.narrative import BayesianNetwork
from ml.agents import AgentMarkovChain

class TraderCareer:
    def __init__(self, config):
        self.config = config
        self.rng = config.rng
        self.day = 1
        self.portfolio_value = config.starting_capital
        self.history = []

        model_path = "ml/models/market_state.pkl"
        if os.path.exists(model_path):
            with open(model_path, "rb") as f:
                self.market_model = pickle.load(f)
        else:
            self.market_model = None

        self.total_days = 5
        self.current_prices = []
        self.sectors = {"Tech": 40, "Finance": 25, "Healthcare": 20, "Energy": 15}
        self.market_volatility = 0.2
        self.market_trend = 0

    def start_day(self):
        self.update_market_conditions()
        self.current_prices = self.generate_price_history()
        return self.get_narrative()

    def update_market_conditions(self):
        if self.market_model:
            econ_val = 0.8 if self.config.economy_state == "expansion" else (0.5 if self.config.economy_state == "stable" else 0.2)
            features = np.array([[econ_val, (self.config.market_sentiment + 1) / 2]])
            preds = self.market_model.predict(features)[0]
            self.market_volatility = preds[0]
            self.market_trend = preds[1]
        else:
            self.market_volatility = 0.2
            self.market_trend = 0

    def generate_price_history(self):
        # Generate 100 points of price history
        prices = [self.portfolio_value]
        for _ in range(99):
            change = self.market_trend + self.rng.get_float(-self.market_volatility, self.market_volatility)
            prices.append(prices[-1] * (1 + change * 0.01))
        return prices

    def get_narrative(self):
        narratives = {
            1: "Day 1: Market Open. Portfolio allocated across sectors. Focus on Asset Analysis.",
            2: "Day 2: Early Gains. Market showing positive momentum. Positive earnings report.",
            3: "Day 3: Volatility Spike. Market swings intraday. Fed announcement expected.",
            4: "Day 4: The Downturn. Supply chain news affects sentiment. Bearish trend emerging.",
            5: "Day 5: Endgame. Final trading session before market close. Portfolio rebalancing critical."
        }
        return narratives.get(self.day, "Another day on the trading floor.")

    def get_current_challenge(self):
        challenges = {
            1: {
                "type": "Asset Analysis",
                "text": "Tech sector is showing high momentum. Do you increase exposure?",
                "options": {
                    "A": "Increase Tech allocation. (Aggressive)",
                    "B": "Maintain current allocation. (Neutral)",
                    "C": "Reduce Tech and move to Healthcare. (Defensive)"
                }
            },
            2: {
                "type": "Resource Allocation",
                "text": "Unexpected positive earnings for Finance. Rebalance?",
                "options": {
                    "A": "Overweight Finance. (Bullish)",
                    "B": "Standard rebalance. (Stable)",
                    "C": "Take profits and hold cash. (Conservative)"
                }
            },
            3: {
                "type": "Fed Announcement",
                "text": "The Fed hints at interest rate hikes. Immediate reaction?",
                "options": {
                    "A": "Hedge with Inverse ETFs. (Risk Mitigation)",
                    "B": "Hold through the volatility. (Long-term view)",
                    "C": "Sell high-beta assets. (Tactical exit)"
                }
            },
            4: {
                "type": "Pressure Response",
                "text": "A sudden flash crash in Energy. What do you do?",
                "options": {
                    "A": "Buy the dip. (High Risk)",
                    "B": "Stop-loss triggered, exit positions. (Protective)",
                    "C": "Hedge with options. (Sophisticated)"
                }
            },
            5: {
                "type": "Sequence Judgment",
                "text": "Final hour of trading. Multiple orders to execute.",
                "options": {
                    "A": "Execute large block orders first. (Liquidity focus)",
                    "B": "Use VWAP algo for all orders. (Efficiency focus)",
                    "C": "Stagger orders to minimize impact. (Discreet)"
                }
            }
        }
        return challenges.get(self.day)

    def resolve_challenge(self, choice):
        challenge = self.get_current_challenge()
        success = True
        profit_pct = 0

        if choice == "A":
            success = self.rng.get_float() > 0.2
            profit_pct = self.rng.get_float(-2, 5)
        elif choice == "B":
            success = self.rng.get_float() > 0.1
            profit_pct = self.rng.get_float(-1, 3)
        elif choice == "C":
            success = self.rng.get_float() > 0.05
            profit_pct = self.rng.get_float(-0.5, 2)

        change = self.portfolio_value * (profit_pct / 100.0)
        self.portfolio_value += change

        self.history.append({
            "day": self.day,
            "type": challenge["type"],
            "choice": choice,
            "profit": change
        })

        self.day += 1
        return {"success": success, "profit": change, "portfolio_value": self.portfolio_value}

    def is_finished(self):
        return self.day > self.total_days
