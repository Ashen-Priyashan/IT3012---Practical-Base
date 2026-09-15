import random
import math
from collections import deque
import heapq


# =========================================================
# GREEDY GRID AGENT
# =========================================================

class GreedyGridAgent:
    """A simple agent that moves randomly around the grid."""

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

        # If food is at the current location,
        # collect it.
        if percept['food_here']:
            return 'Suck'

        # If there is a wall ahead,
        # turn left.
        if percept['wall_ahead']:
            return 'Left'

        # Otherwise move forward.
        return 'Forward'


# =========================================================
# LAB 02 - MODEL-BASED AGENT
# =========================================================

class ModelBasedAgent:

    def __init__(self):

        self.visited_cells = set()

        self.percept_history = []

        self.position = (0, 0)

        self.facing = 'Right'

        self.last_action = None

    def sense_and_act(self, percept):

        # -----------------------------------------------
        # UPDATE INTERNAL MEMORY
        # -----------------------------------------------

        self.visited_cells.add(
            self.position
        )

        current_percept = (
            percept['wall_ahead'],
            percept['food_here']
        )

        self.percept_history.append(
            current_percept
        )

        # -----------------------------------------------
        # FOOD
        # -----------------------------------------------

        if percept['food_here']:

            self.last_action = 'Suck'

            return 'Suck'

        # -----------------------------------------------
        # WALL AHEAD
        # -----------------------------------------------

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

        # -----------------------------------------------
        # CALCULATE NEXT POSITION
        # -----------------------------------------------

        next_position = (
            self.get_next_position()
        )

        # -----------------------------------------------
        # AVOID VISITED CELL
        # -----------------------------------------------

        if next_position in self.visited_cells:

            self.turn_right()

            self.last_action = 'Right'

            return 'Right'

        # -----------------------------------------------
        # MOVE FORWARD
        # -----------------------------------------------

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
# LAB 03 / LAB 04 - SEARCH AGENT
# =========================================================

class SearchAgent:

    """
    Search-based goal agent.

    Supported algorithms:

        BFS
        DFS
        UCS
        AStar

    Lab 04 adds:

        Manhattan Distance
        Euclidean Distance
        A* Search
    """

    def __init__(self):

        # -----------------------------------------------
        # CURRENT OFFLINE PLAN
        # -----------------------------------------------

        self.plan = []

        # -----------------------------------------------
        # ACTIVE SEARCH ALGORITHM
        # -----------------------------------------------

        # Available:
        #
        # BFS
        # DFS
        # UCS
        # AStar
        #
        self.active_algo = 'AStar'

        # -----------------------------------------------
        # A* HEURISTIC
        # -----------------------------------------------

        # Available:
        #
        # manhattan
        # euclidean
        #
        self.heuristic_type = 'manhattan'

    # =====================================================
    # GET VALID NEIGHBOURS
    # =====================================================

    def get_neighbors(
        self,
        position,
        walls,
        grid_size
    ):
        """
        Generate valid neighbouring states.

        Movement:
            Up
            Down
            Left
            Right
        """

        x, y = position

        width, height = grid_size

        walls = set(walls)

        candidates = [

            ((x, y + 1), 'Up'),

            ((x, y - 1), 'Down'),

            ((x - 1, y), 'Left'),

            ((x + 1, y), 'Right')

        ]

        neighbors = []

        for next_position, action in candidates:

            nx, ny = next_position

            # -------------------------------------------
            # GRID BOUNDARY
            # -------------------------------------------

            if nx < 0 or nx >= width:
                continue

            if ny < 0 or ny >= height:
                continue

            # -------------------------------------------
            # WALL
            # -------------------------------------------

            if next_position in walls:
                continue

            neighbors.append(
                (
                    next_position,
                    action
                )
            )

        return neighbors

    # =====================================================
    # BFS
    # =====================================================

    def bfs_search(
        self,
        start,
        goal,
        walls,
        grid_size
    ):
        """
        Breadth-First Search.

        Uses a FIFO queue.
        """

        start = tuple(start)

        goal = tuple(goal)

        frontier = deque()

        frontier.append(
            (
                start,
                []
            )
        )

        reached = {
            start
        }

        while frontier:

            current, path = (
                frontier.popleft()
            )

            # -------------------------------------------
            # GOAL
            # -------------------------------------------

            if current == goal:

                return path

            # -------------------------------------------
            # EXPAND
            # -------------------------------------------

            for next_position, action in self.get_neighbors(
                current,
                walls,
                grid_size
            ):

                if next_position not in reached:

                    reached.add(
                        next_position
                    )

                    new_path = (
                        path
                        + [action]
                    )

                    frontier.append(
                        (
                            next_position,
                            new_path
                        )
                    )

        return None

    # =====================================================
    # DFS
    # =====================================================

    def dfs_search(
        self,
        start,
        goal,
        walls,
        grid_size
    ):
        """
        Depth-First Search.

        Uses a LIFO stack.
        """

        start = tuple(start)

        goal = tuple(goal)

        frontier = [
            (
                start,
                []
            )
        ]

        reached = {
            start
        }

        while frontier:

            current, path = (
                frontier.pop()
            )

            # -------------------------------------------
            # GOAL
            # -------------------------------------------

            if current == goal:

                return path

            # -------------------------------------------
            # EXPAND
            # -------------------------------------------

            for next_position, action in self.get_neighbors(
                current,
                walls,
                grid_size
            ):

                if next_position not in reached:

                    reached.add(
                        next_position
                    )

                    new_path = (
                        path
                        + [action]
                    )

                    frontier.append(
                        (
                            next_position,
                            new_path
                        )
                    )

        return None

    # =====================================================
    # UCS
    # =====================================================

    def ucs_search(
        self,
        start,
        goal,
        walls,
        grid_size
    ):
        """
        Uniform-Cost Search.

        Priority is based on g(n).
        """

        start = tuple(start)

        goal = tuple(goal)

        frontier = []

        counter = 0

        heapq.heappush(
            frontier,
            (
                0,
                counter,
                start,
                []
            )
        )

        reached = {
            start: 0
        }

        while frontier:

            cost, _, current, path = (
                heapq.heappop(frontier)
            )

            # -------------------------------------------
            # IGNORE OUTDATED ENTRY
            # -------------------------------------------

            if cost != reached.get(current):

                continue

            # -------------------------------------------
            # GOAL
            # -------------------------------------------

            if current == goal:

                return path

            # -------------------------------------------
            # EXPAND
            # -------------------------------------------

            for next_position, action in self.get_neighbors(
                current,
                walls,
                grid_size
            ):

                new_cost = (
                    cost + 1
                )

                if (
                    next_position not in reached
                    or new_cost < reached[next_position]
                ):

                    reached[next_position] = (
                        new_cost
                    )

                    counter += 1

                    new_path = (
                        path
                        + [action]
                    )

                    heapq.heappush(
                        frontier,
                        (
                            new_cost,
                            counter,
                            next_position,
                            new_path
                        )
                    )

        return None

    # =====================================================
    # MANHATTAN DISTANCE
    # =====================================================

    def manhattan_distance(
        self,
        pos,
        goal
    ):
        """
        Manhattan Distance:

        h(n) =
            |x1 - x2|
            +
            |y1 - y2|
        """

        return (
            abs(pos[0] - goal[0])
            +
            abs(pos[1] - goal[1])
        )

    # =====================================================
    # EUCLIDEAN DISTANCE
    # =====================================================

    def euclidean_distance(
        self,
        pos,
        goal
    ):
        """
        Euclidean Distance:

        h(n) =
            sqrt(
                (x1 - x2)^2
                +
                (y1 - y2)^2
            )
        """

        return math.sqrt(
            (
                pos[0]
                - goal[0]
            ) ** 2
            +
            (
                pos[1]
                - goal[1]
            ) ** 2
        )

    # =====================================================
    # SELECT HEURISTIC
    # =====================================================

    def calculate_heuristic(
        self,
        pos,
        goal,
        heuristic_type='manhattan'
    ):

        if heuristic_type == 'manhattan':

            return self.manhattan_distance(
                pos,
                goal
            )

        elif heuristic_type == 'euclidean':

            return self.euclidean_distance(
                pos,
                goal
            )

        else:

            raise ValueError(
                "Unknown heuristic. "
                "Use 'manhattan' or 'euclidean'."
            )

    # =====================================================
    # A* SEARCH
    # =====================================================

    def astar_search(
        self,
        start_pos,
        goal_pos,
        walls,
        grid_size,
        heuristic_type='manhattan'
    ):
        """
        A* Search.

        Evaluation function:

            f(n) = g(n) + h(n)

        Queue tuple:

            (
                f_cost,
                g_cost,
                current_pos,
                path_taken
            )
        """

        start_pos = tuple(
            start_pos
        )

        goal_pos = tuple(
            goal_pos
        )

        # -----------------------------------------------
        # PRIORITY QUEUE
        # -----------------------------------------------

        frontier = []

        # -----------------------------------------------
        # INITIAL COST
        # -----------------------------------------------

        g_cost = 0

        h_cost = self.calculate_heuristic(
            start_pos,
            goal_pos,
            heuristic_type
        )

        f_cost = (
            g_cost
            + h_cost
        )

        # -----------------------------------------------
        # PUSH START NODE
        # -----------------------------------------------

        heapq.heappush(
            frontier,
            (
                f_cost,
                g_cost,
                start_pos,
                []
            )
        )

        # -----------------------------------------------
        # REACHED STATES
        # -----------------------------------------------

        reached_states = set()

        # -----------------------------------------------
        # SEARCH LOOP
        # -----------------------------------------------

        while frontier:

            (
                current_f,
                current_g,
                current_pos,
                path_taken
            ) = heapq.heappop(
                frontier
            )

            # -------------------------------------------
            # GOAL CHECK
            # -------------------------------------------

            if current_pos == goal_pos:

                return path_taken

            # -------------------------------------------
            # ALREADY REACHED
            # -------------------------------------------

            if current_pos in reached_states:

                continue

            # -------------------------------------------
            # MARK REACHED
            # -------------------------------------------

            reached_states.add(
                current_pos
            )

            # -------------------------------------------
            # EXPAND NEIGHBOURS
            # -------------------------------------------

            for next_pos, action in self.get_neighbors(
                current_pos,
                walls,
                grid_size
            ):

                # ---------------------------------------
                # SKIP REACHED
                # ---------------------------------------

                if next_pos in reached_states:

                    continue

                # ---------------------------------------
                # NEW g(n)
                # ---------------------------------------

                new_g = (
                    current_g + 1
                )

                # ---------------------------------------
                # NEW h(n)
                # ---------------------------------------

                new_h = self.calculate_heuristic(
                    next_pos,
                    goal_pos,
                    heuristic_type
                )

                # ---------------------------------------
                # NEW f(n)
                # ---------------------------------------

                new_f = (
                    new_g
                    + new_h
                )

                # ---------------------------------------
                # NEW PATH
                # ---------------------------------------

                new_path = (
                    path_taken
                    + [action]
                )

                # ---------------------------------------
                # PUSH
                # ---------------------------------------

                heapq.heappush(
                    frontier,
                    (
                        new_f,
                        new_g,
                        next_pos,
                        new_path
                    )
                )

        # No path exists.
        return None

    # =====================================================
    # FIND CLOSEST FOOD
    # =====================================================

    def find_closest_food(
        self,
        start,
        all_food
    ):
        """
        Select the food pellet with the smallest
        Manhattan distance from the current position.
        """

        if not all_food:

            return None

        return min(
            all_food,
            key=lambda food: (
                abs(
                    food[0]
                    - start[0]
                )
                +
                abs(
                    food[1]
                    - start[1]
                )
            )
        )

    # =====================================================
    # SEARCH DISPATCHER
    # =====================================================

    def search(
        self,
        start,
        goal,
        walls,
        grid_size
    ):
        """
        Run whichever search algorithm is active.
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

        elif self.active_algo == 'AStar':

            return self.astar_search(
                start,
                goal,
                walls,
                grid_size,
                self.heuristic_type
            )

        else:

            raise ValueError(
                f"Unknown algorithm: "
                f"{self.active_algo}. "
                f"Use BFS, DFS, UCS, or AStar."
            )

    # =====================================================
    # CONVERT SEARCH DIRECTION TO GAME ACTION
    # =====================================================

    def direction_to_action(
        self,
        direction
    ):
        """
        Lab 02 uses Left and Right as turning actions.

        Therefore Lab 03/04 use separate absolute movement
        actions so that the old agents are not broken.
        """

        return (
            'Move'
            + direction
        )

    # =====================================================
    # SENSE AND ACT
    # =====================================================

    def sense_and_act(
        self,
        percept
    ):
        """
        Create an offline plan when no plan exists,
        then execute one action from the plan.
        """

        # -----------------------------------------------
        # FOOD CURRENTLY AT AGENT
        # -----------------------------------------------

        if percept.get(
            'food_here',
            False
        ):

            return 'Suck'

        # -----------------------------------------------
        # CREATE NEW PLAN
        # -----------------------------------------------

        if not self.plan:

            # -------------------------------------------
            # CURRENT POSITION
            # -------------------------------------------

            start = tuple(
                percept['agent_pos']
            )

            # -------------------------------------------
            # REMAINING FOOD
            # -------------------------------------------

            all_food = [
                tuple(food)
                for food in percept['all_food']
            ]

            # -------------------------------------------
            # WORLD MODEL
            # -------------------------------------------

            walls = set(
                percept['walls']
            )

            grid_size = tuple(
                percept['grid_size']
            )

            # -------------------------------------------
            # NO FOOD
            # -------------------------------------------

            if not all_food:

                return 'Suck'

            # -------------------------------------------
            # CLOSEST FOOD
            # -------------------------------------------

            goal = self.find_closest_food(
                start,
                all_food
            )

            # -------------------------------------------
            # RUN SEARCH
            # -------------------------------------------

            self.plan = self.search(
                start,
                goal,
                walls,
                grid_size
            )

            # -------------------------------------------
            # NO SOLUTION
            # -------------------------------------------

            if self.plan is None:

                self.plan = []

                return 'Stay'

        # -----------------------------------------------
        # EXECUTE ONE PLANNED ACTION
        # -----------------------------------------------

        direction = (
            self.plan.pop(0)
        )

        return self.direction_to_action(
            direction
        )


# =========================================================
# HEURISTIC TEST
# =========================================================

if __name__ == "__main__":

    agent = SearchAgent()

    start = (0, 0)

    goal = (3, 4)

    print(
        "Manhattan Distance:",
        agent.manhattan_distance(
            start,
            goal
        )
    )

    print(
        "Euclidean Distance:",
        agent.euclidean_distance(
            start,
            goal
        )
    )

    # Expected:
    #
    # Manhattan Distance: 7
    # Euclidean Distance: 5.0