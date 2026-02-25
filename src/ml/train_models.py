import numpy as np
import xgboost as xgb
import pickle
from pathlib import Path

def train_patient_model():
    # Features: [economy_health (0-1), volatility (0-1), player_skill (0-1), case_progress (0-1), noise (0-1)]
    # Targets: [age_norm, comorbidities_norm, bp_norm, risk, duration_norm]

    X = np.random.rand(1000, 5)
    # Create some relationship
    y = np.zeros((1000, 5))
    y[:, 3] = (X[:, 1] * 0.5 + X[:, 3] * 0.3 + X[:, 4] * 0.2) # Higher volatility/progress/noise -> higher risk
    y[:, 0] = 0.5 + 0.2 * X[:, 3] # Progress increases age slightly
    y[:, 1] = X[:, 3] * 0.5 # Progress increases comorbidities
    y[:, 2] = 0.5 + 0.1 * X[:, 1] # Volatility increases BP
    y[:, 4] = 0.4 + 0.4 * y[:, 3] # Risk increases duration

    model = xgb.XGBRegressor(objective='reg:squarederror')
    model.fit(X, y)

    output_path = Path("ml/models/patient_risk.pkl")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        pickle.dump(model, f)
    print(f"Patient risk model saved to {output_path}")

def train_market_model():
    # Features: [economy_state (0, 0.5, 1), sentiment (0-1)]
    # Targets: [volatility, trend]

    X = np.random.rand(1000, 2)
    y = np.zeros((1000, 2))
    y[:, 0] = X[:, 0] * 0.6 + 0.2 # Economy state affects volatility
    y[:, 1] = (X[:, 1] - 0.5) * 2 # Sentiment affects trend

    model = xgb.XGBRegressor(objective='reg:squarederror')
    model.fit(X, y)

    output_path = Path("ml/models/market_state.pkl")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        pickle.dump(model, f)
    print(f"Market state model saved to {output_path}")

if __name__ == "__main__":
    train_patient_model()
    train_market_model()
