import random


class GreedyGridAgent:
    """A simple agent that tries to move around systematically to clear the grid."""

    def __init__(self):
        self.actions_pool = [
            'Up',
            'Down',
            'Left',
            'Right'
        ]

    def sense_and_act(self, percept: dict) -> str:
        return random.choice(self.actions_pool)


# =========================================================
# LAB 02 - SIMPLE REFLEX AGENT
# =========================================================

class SimpleReflexAgent:

    def sense_and_act(self, percept):

        # Condition 1:
        # IF food is here THEN suck
        if percept['food_here']:
            return 'Suck'

        # Condition 2:
        # IF wall is ahead THEN turn left
        if percept['wall_ahead']:
            return 'Left'

        # Condition 3:
        # ELSE move forward
        return 'Forward'


# =========================================================
# LAB 02 - MODEL-BASED AGENT
# =========================================================

class ModelBasedAgent:

    def __init__(self):

        # Internal memory
        self.visited_cells = set()

        # Agent's estimated position
        self.position = (0, 0)

        # Agent's estimated direction
        self.facing = 'Right'

        # Remember the last action
        self.last_action = None

        # Remember previous percepts
        self.percept_history = []

    def sense_and_act(self, percept):

        # -----------------------------------
        # UPDATE INTERNAL STATE
        # -----------------------------------

        # Remember current position
        self.visited_cells.add(
            self.position
        )

        # Remember current percept
        current_percept = (
            percept['wall_ahead'],
            percept['food_here']
        )

        self.percept_history.append(
            current_percept
        )

        # -----------------------------------
        # RULE 1
        # IF FOOD IS HERE
        # THEN SUCK
        # -----------------------------------

        if percept['food_here']:

            self.last_action = 'Suck'

            return 'Suck'

        # -----------------------------------
        # RULE 2
        # IF WALL AHEAD
        # THEN TURN RIGHT
        # -----------------------------------

        if percept['wall_ahead']:

            self.turn_right()

            self.last_action = 'Right'

            return 'Right'

        # -----------------------------------
        # CHECK NEXT CELL
        # -----------------------------------

        next_position = self.get_next_position()

        # -----------------------------------
        # RULE 3
        # IF NEXT CELL WAS VISITED
        # THEN TURN RIGHT
        # -----------------------------------

        if next_position in self.visited_cells:

            self.turn_right()

            self.last_action = 'Right'

            return 'Right'

        # -----------------------------------
        # RULE 4
        # OTHERWISE MOVE FORWARD
        # -----------------------------------

        self.position = next_position

        self.last_action = 'Forward'

        return 'Forward'

    def get_next_position(self):

        x, y = self.position

        if self.facing == 'Up':
            return (x, y + 1)

        elif self.facing == 'Down':
            return (x, y - 1)

        elif self.facing == 'Left':
            return (x - 1, y)

        else:
            return (x + 1, y)

    def turn_right(self):

        if self.facing == 'Up':
            self.facing = 'Right'

        elif self.facing == 'Right':
            self.facing = 'Down'

        elif self.facing == 'Down':
            self.facing = 'Left'

        elif self.facing == 'Left':
            self.facing = 'Up'