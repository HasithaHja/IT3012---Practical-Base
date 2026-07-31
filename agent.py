# agent.py
import random


class GreedyGridAgent:
    """A simple agent that tries to move around systematically to clear the grid."""

    def __init__(self):
        self.actions_pool = ['Up', 'Down', 'Left', 'Right']

    def sense_and_act(self, percept: dict) -> str:
        # Simple heuristic or fallback random sweep
        return random.choice(self.actions_pool)


class SimpleReflexAgent:
    """Reacts purely to the current percept via fixed condition-action rules; keeps no memory between calls."""

    def sense_and_act(self, percept: dict) -> str:
        if percept['food_here']:
            action = 'Up'       # "Suck": consume the food at this cell
        elif percept['wall_ahead']:
            action = 'Left'     # "Turn left": blocked, so try a different direction
        else:
            action = 'Up'       # "Move forward": nothing special, keep going
        return action


class ModelBasedAgent:
    """A model-based reflex agent: remembers which actions it already tried against the
    current obstacle, so it can escape situations a SimpleReflexAgent would loop on forever."""

    def __init__(self):
        self.last_action = None      # Action taken on the previous step
        self.last_percept = None     # Percept received on the previous step
        self.tried_actions = set()   # Actions already attempted while stuck on the SAME wall

    def sense_and_act(self, percept: dict) -> str:
        # --- Update internal state (Transition & Sensor Model) ---
        if percept == self.last_percept:
            if self.last_action is not None:
                self.tried_actions.add(self.last_action)
        else:
            self.tried_actions = set()   # New situation: forget what was tried against the old one

        # --- Condition-Action rules, now querying memory ---
        if percept['food_here']:
            action = 'Up'
        elif percept['wall_ahead']:
            if 'Left' not in self.tried_actions:
                action = 'Left'
            elif 'Right' not in self.tried_actions:
                action = 'Right'
            elif 'Down' not in self.tried_actions:
                action = 'Down'
            else:
                action = 'Up'
        else:
            action = 'Up'

        # --- Record this step so the next call can compare against it ---
        self.last_percept = percept
        self.last_action = action
        return action