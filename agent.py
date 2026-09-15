import random
from collections import deque
import heapq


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
        self.percept_history = []

        # Internal model of the agent's position
        self.position = (0, 0)

        # Internal model of the direction
        self.facing = 'Right'

        # Remember the last action
        self.last_action = None

    def sense_and_act(self, percept):

        # -----------------------------------
        # UPDATE INTERNAL STATE
        # -----------------------------------

        self.visited_cells.add(self.position)

        current_percept = (
            percept['wall_ahead'],
            percept['food_here']
        )

        self.percept_history.append(current_percept)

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
        # WALL AHEAD
        # -----------------------------------

        if percept['wall_ahead']:

            if (
                self.last_action == 'Right'
                and len(self.percept_history) >= 2
                and self.percept_history[-2] == current_percept
            ):
                self.turn_left()
                self.last_action = 'Left'
                return 'Left'

            self.turn_right()
            self.last_action = 'Right'
            return 'Right'

        # -----------------------------------
        # CALCULATE NEXT POSITION
        # -----------------------------------

        next_position = self.get_next_position()

        # -----------------------------------
        # CHECK MEMORY
        # -----------------------------------

        if next_position in self.visited_cells:

            self.turn_right()
            self.last_action = 'Right'

            return 'Right'

        # -----------------------------------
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

    def turn_left(self):

        if self.facing == 'Up':
            self.facing = 'Left'

        elif self.facing == 'Left':
            self.facing = 'Down'

        elif self.facing == 'Down':
            self.facing = 'Right'

        elif self.facing == 'Right':
            self.facing = 'Up'


# =========================================================
# LAB 03 - GOAL-BASED / SEARCH AGENT
# =========================================================

class SearchAgent:
    """
    Goal-based agent for Practical 03.

    Supports:
        BFS - Breadth-First Search
        DFS - Depth-First Search
        UCS - Uniform-Cost Search

    The agent first creates an offline plan and then
    executes that plan one action at a time.
    """

    def __init__(self):

        # Offline plan
        self.plan = []

        # Algorithm currently being used
        # Change to 'DFS' or 'UCS' to compare.
        self.active_algo = 'BFS'

    # =====================================================
    # COMMON SEARCH HELPER
    # =====================================================

    def get_neighbors(self, position, walls, grid_size):
        """
        Return all valid neighbouring states.

        Each result is:
            (next_position, action)

        Actions represent absolute grid movement.
        """

        x, y = position

        width, height = grid_size

        walls = set(walls)

        # Fixed order makes the search behaviour reproducible.
        candidates = [
            ((x, y + 1), 'Up'),
            ((x, y - 1), 'Down'),
            ((x - 1, y), 'Left'),
            ((x + 1, y), 'Right')
        ]

        neighbors = []

        for next_position, action in candidates:

            nx, ny = next_position

            # -----------------------------------
            # CHECK GRID BOUNDARY
            # -----------------------------------

            if nx < 0 or nx >= width:
                continue

            if ny < 0 or ny >= height:
                continue

            # -----------------------------------
            # CHECK WALL
            # -----------------------------------

            if next_position in walls:
                continue

            neighbors.append(
                (next_position, action)
            )

        return neighbors

    # =====================================================
    # BFS - BREADTH-FIRST SEARCH
    # =====================================================

    def bfs_search(self, start, goal, walls, grid_size):
        """
        Breadth-First Search.

        Uses:
            FIFO queue
            deque.popleft()

        Returns:
            List of actions if a path exists.
            None if no path exists.
        """

        start = tuple(start)
        goal = tuple(goal)

        # -----------------------------------
        # FRONTIER
        # -----------------------------------

        frontier = deque()

        frontier.append(
            (start, [])
        )

        # -----------------------------------
        # REACHED SET
        # -----------------------------------

        reached = {start}

        # -----------------------------------
        # SEARCH
        # -----------------------------------

        while frontier:

            current, path = frontier.popleft()

            # Goal reached
            if current == goal:
                return path

            # Expand current state
            for next_position, action in self.get_neighbors(
                current,
                walls,
                grid_size
            ):

                if next_position not in reached:

                    # Mark state as reached
                    reached.add(next_position)

                    # Add action to path
                    new_path = path + [action]

                    # Add to FIFO queue
                    frontier.append(
                        (
                            next_position,
                            new_path
                        )
                    )

        # No solution
        return None

    # =====================================================
    # DFS - DEPTH-FIRST SEARCH
    # =====================================================

    def dfs_search(self, start, goal, walls, grid_size):
        """
        Depth-First Search.

        Uses:
            LIFO stack
            list.pop()

        Returns:
            List of actions if a path exists.
            None if no path exists.
        """

        start = tuple(start)
        goal = tuple(goal)

        # -----------------------------------
        # FRONTIER
        # -----------------------------------

        frontier = [
            (start, [])
        ]

        # -----------------------------------
        # REACHED SET
        # -----------------------------------

        reached = {start}

        # -----------------------------------
        # SEARCH
        # -----------------------------------

        while frontier:

            current, path = frontier.pop()

            # Goal reached
            if current == goal:
                return path

            # Expand current state
            for next_position, action in self.get_neighbors(
                current,
                walls,
                grid_size
            ):

                if next_position not in reached:

                    # Mark as reached
                    reached.add(next_position)

                    # Add action
                    new_path = path + [action]

                    # Add to LIFO stack
                    frontier.append(
                        (
                            next_position,
                            new_path
                        )
                    )

        # No solution
        return None

    # =====================================================
    # UCS - UNIFORM-COST SEARCH
    # =====================================================

    def ucs_search(self, start, goal, walls, grid_size):
        """
        Uniform-Cost Search.

        Uses:
            heapq priority queue

        Priority:
            Total path cost g(n)

        Every movement in this grid has cost 1.
        """

        start = tuple(start)
        goal = tuple(goal)

        # -----------------------------------
        # PRIORITY QUEUE
        # -----------------------------------

        frontier = []

        # Used to break ties between equal-cost nodes.
        counter = 0

        # Initial state has cost 0.
        heapq.heappush(
            frontier,
            (
                0,
                counter,
                start,
                []
            )
        )

        # -----------------------------------
        # REACHED / BEST COST
        # -----------------------------------

        reached = {
            start: 0
        }

        # -----------------------------------
        # SEARCH
        # -----------------------------------

        while frontier:

            cost, _, current, path = heapq.heappop(
                frontier
            )

            # Ignore an outdated queue entry.
            if cost != reached.get(current):
                continue

            # Goal reached
            if current == goal:
                return path

            # Expand current state
            for next_position, action in self.get_neighbors(
                current,
                walls,
                grid_size
            ):

                # Every movement costs 1.
                new_cost = cost + 1

                # If this is the first time reaching the state
                # or we found a cheaper path.
                if (
                    next_position not in reached
                    or new_cost < reached[next_position]
                ):

                    reached[next_position] = new_cost

                    counter += 1

                    new_path = path + [action]

                    heapq.heappush(
                        frontier,
                        (
                            new_cost,
                            counter,
                            next_position,
                            new_path
                        )
                    )

        # No solution
        return None

    # =====================================================
    # SEARCH DISPATCHER
    # =====================================================

    def search(self, start, goal, walls, grid_size):
        """
        Select and execute the currently active algorithm.
        """

        if self.active_algo == 'BFS':

            return self.bfs_search(
                start,
                goal,
                walls,
                grid_size
            )

        elif self.active_algo == 'DFS':

            return self.dfs_search(
                start,
                goal,
                walls,
                grid_size
            )

        elif self.active_algo == 'UCS':

            return self.ucs_search(
                start,
                goal,
                walls,
                grid_size
            )

        else:

            raise ValueError(
                f"Unknown search algorithm: {self.active_algo}. "
                "Use 'BFS', 'DFS', or 'UCS'."
            )

    # =====================================================
    # FIND CLOSEST FOOD
    # =====================================================

    def find_closest_food(self, start, all_food):
        """
        Find the closest food pellet using Manhattan distance.
        """

        if not all_food:
            return None

        return min(
            all_food,
            key=lambda food: (
                abs(food[0] - start[0])
                + abs(food[1] - start[1])
            )
        )

    # =====================================================
    # CONVERT SEARCH DIRECTION TO ENVIRONMENT ACTION
    # =====================================================

    def direction_to_action(self, direction):
        """
        Search algorithms use:

            Up
            Down
            Left
            Right

        The visual Lab 02 environment already uses
        Left and Right as turning actions.

        Therefore Lab 03 uses:

            MoveUp
            MoveDown
            MoveLeft
            MoveRight

        so Lab 02 behaviour remains unchanged.
        """

        return f'Move{direction}'

    # =====================================================
    # SENSE AND ACT
    # =====================================================

    def sense_and_act(self, percept):
        """
        Create a complete offline plan when the current plan
        is empty, then execute one action from that plan.
        """

        # -----------------------------------
        # FOOD AT CURRENT POSITION
        # -----------------------------------

        if percept.get('food_here', False):

            return 'Suck'

        # -----------------------------------
        # CREATE NEW PLAN
        # -----------------------------------

        if not self.plan:

            start = tuple(
                percept['agent_pos']
            )

            all_food = [
                tuple(food)
                for food in percept['all_food']
            ]

            walls = set(
                percept['walls']
            )

            grid_size = tuple(
                percept['grid_size']
            )

            # -----------------------------------
            # NO FOOD
            # -----------------------------------

            if not all_food:
                return 'Suck'

            # -----------------------------------
            # FIND CLOSEST FOOD
            # -----------------------------------

            goal = self.find_closest_food(
                start,
                all_food
            )

            # -----------------------------------
            # RUN SEARCH ALGORITHM
            # -----------------------------------

            self.plan = self.search(
                start,
                goal,
                walls,
                grid_size
            )

            # -----------------------------------
            # NO PATH FOUND
            # -----------------------------------

            if self.plan is None:

                self.plan = []

                return 'Stay'

        # -----------------------------------
        # EXECUTE ONE STEP OF OFFLINE PLAN
        # -----------------------------------

        direction = self.plan.pop(0)

        return self.direction_to_action(
            direction
        )