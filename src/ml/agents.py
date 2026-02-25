import numpy as np

class AgentMarkovChain:
    def __init__(self, states, transition_matrix):
        """
        states: ['Happy', 'Neutral', 'Stressed', 'Angry']
        transition_matrix: 2D numpy array
        """
        self.states = states
        self.transition_matrix = transition_matrix
        self.current_state_idx = states.index('Neutral') if 'Neutral' in states else 0

    def transition(self, rng, bonus_probs=None):
        probs = self.transition_matrix[self.current_state_idx].copy()
        if bonus_probs is not None:
            probs += bonus_probs
            probs = np.clip(probs, 0, 1)
            probs /= probs.sum()

        next_state_idx = rng.np_rng.choice(len(self.states), p=probs)
        self.current_state_idx = next_state_idx
        return self.states[next_state_idx]

    @property
    def current_state(self):
        return self.states[self.current_state_idx]

# Default matrices
SURGEON_TEAM_MATRIX = np.array([
    [0.7, 0.2, 0.1, 0.0], # Happy -> H, N, S, A
    [0.2, 0.6, 0.2, 0.0], # Neutral
    [0.0, 0.3, 0.5, 0.2], # Stressed
    [0.0, 0.1, 0.4, 0.5], # Angry
])

class TeamMember:
    def __init__(self, name, role, archetype):
        self.name = name
        self.role = role
        self.archetype = archetype
        self.relationship = 0.5 # 0 to 1
        self.mood_chain = AgentMarkovChain(['Happy', 'Neutral', 'Stressed', 'Angry'], SURGEON_TEAM_MATRIX)

    def update_mood(self, rng, event_impact=0):
        bonus = np.zeros(4)
        if event_impact < -0.5: # Negative event
            bonus[2] = 0.2 # Increase stress prob
            bonus[3] = 0.1 # Increase anger prob
        elif event_impact > 0.5: # Positive event
            bonus[0] = 0.3 # Increase happy prob

        self.mood_chain.transition(rng, bonus_probs=bonus if event_impact != 0 else None)
        return self.mood_chain.current_state
