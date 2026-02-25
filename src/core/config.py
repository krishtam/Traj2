from .rng import WorldRNG

class WorldConfig:
    def __init__(self, seed, career):
        self.seed = seed
        self.career = career
        self.rng = WorldRNG(seed)

        # Economy state generated from seed
        self.economy_state = self.rng.choice(["expansion", "stable", "contraction"], name="economy_state")
        self.volatility = self.rng.get_float(0.1, 0.9, name="volatility")

        if career == "surgeon":
            self.setup_surgeon()
        elif career == "trader":
            self.setup_trader()

    def setup_surgeon(self):
        self.hospital_reputation = 70.0
        self.patient_success_rate = 0.85
        self.signal_noise_level = self.volatility * 0.5
        self.daily_cases = 5

    def setup_trader(self):
        self.starting_capital = 500000.0
        self.market_sentiment = self.rng.get_float(-1.0, 1.0, name="market_sentiment")
        self.daily_duration_minutes = 390  # 9:30 AM to 4:00 PM
