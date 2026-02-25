import numpy as np

class BayesianNetwork:
    def __init__(self, structure):
        """
        structure = {
            'event_name': {
                'parents': ['parent1', ...],
                'prob_table': {
                    (True, False, ...): 0.8,
                    ...
                }
            }
        }
        """
        self.structure = structure

    def evaluate(self, event_name, parent_states, rng):
        node = self.structure.get(event_name)
        if not node:
            return False

        prob = node['prob_table'].get(tuple(parent_states), 0.5)
        return rng.get_float(0.0, 1.0, name=f"bayesian_{event_name}") < prob

# Example structure for Surgeon
SURGEON_EVENT_NETWORK = {
    "surgery_complication": {
        "parents": [],
        "prob_table": {
            (): 0.15,
        }
    },
    "admin_pressure": {
        "parents": ["surgery_complication"],
        "prob_table": {
            (False,): 0.10,
            (True,): 0.60,
        }
    },
    "blood_shortage": {
        "parents": ["admin_pressure", "economy_bad"],
        "prob_table": {
            (False, False): 0.05,
            (False, True): 0.20,
            (True, False): 0.15,
            (True, True): 0.50,
        }
    },
}
