import random
import numpy as np

class WorldRNG:
    def __init__(self, seed):
        self.seed = seed
        self.random = random.Random(seed)
        self.np_rng = np.random.default_rng(seed)
        self.draw_history = []

    def get_int(self, min_val, max_val, name="unnamed"):
        val = self.random.randint(min_val, max_val)
        self.draw_history.append((name, val))
        return val

    def get_float(self, min_val=0.0, max_val=1.0, name="unnamed"):
        val = self.random.uniform(min_val, max_val)
        self.draw_history.append((name, val))
        return val

    def choice(self, seq, name="unnamed"):
        val = self.random.choice(seq)
        self.draw_history.append((name, val))
        return val
