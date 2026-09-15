import random
import tkinter as tk


# =========================================================
# VISUAL GRID ENVIRONMENT
# =========================================================

class VisualGridHuntGame:
    """
    Grid environment used by the IT3012 practicals.
    """

    def __init__(
        self,
        width=12,
        height=12,
        num_food=15,
        num_opponents=0,
        custom_walls=None
    ):

        self.width = width

        self.height = height

        # =================================================
        # AGENT
        # =================================================

        self.agent_pos = [
            0,
            0
        ]

        self.facing = 'Right'

        # =================================================
        # WALLS
        # =================================================

        if custom_walls is not None:

            self.walls = set(
                custom_walls
            )

        else:

            self.walls = {
                (2, 2),
                (2, 3),
                (5, 5),
                (6, 5),
                (3, 7)
            }

        # =================================================
        # FOOD
        # =================================================

        self.food_positions = set()

        while len(
            self.food_positions
        ) < num_food:

            fx = random.randint(
                0,
                self.width - 1
            )

            fy = random.randint(
                0,
                self.height - 1
            )

            food = (
                fx,
                fy
            )

            if (
                food != (0, 0)
                and food not in self.walls
            ):

                self.food_positions.add(
                    food
                )

        # =================================================
        # OPPONENTS
        # =================================================

        self.opponents = []

        while len(
            self.opponents
        ) < num_opponents:

            ox = random.randint(
                0,
                self.width - 1
            )

            oy = random.randint(
                0,
                self.height - 1
            )

            opponent = [
                ox,
                oy
            ]

            opponent_tuple = tuple(
                opponent
            )

            if (
                opponent_tuple != (0, 0)
                and opponent_tuple not in self.walls
                and opponent_tuple not in self.food_positions
            ):

                self.opponents.append(
                    opponent
                )

        # =================================================
        # TOXIC TRAPS
        # =================================================

        self.toxic_traps = set()

        while len(
            self.toxic_traps
        ) < 5:

            tx = random.randint(
                0,
                self.width - 1
            )

            ty = random.randint(
                0,
                self.height - 1
            )

            trap = (
                tx,
                ty
            )

            opponent_positions = [
                tuple(opponent)
                for opponent in self.opponents
            ]

            if (
                trap != (0, 0)
                and trap not in self.walls
                and trap not in self.food_positions
                and trap not in opponent_positions
            ):

                self.toxic_traps.add(
                    trap
                )

        # =================================================
        # GAME STATE
        # =================================================

        self.score = 0

        self.steps = 0

        self.collision = False

    # =====================================================
    # PERCEPT
    # =====================================================

    def get_percept(self):

        x, y = self.agent_pos

        # =================================================
        # CELL AHEAD
        # =================================================

        front_x = x

        front_y = y

        if self.facing == 'Up':

            front_y += 1

        elif self.facing == 'Down':

            front_y -= 1

        elif self.facing == 'Left':

            front_x -= 1

        elif self.facing == 'Right':

            front_x += 1

        # =================================================
        # OUTSIDE GRID
        # =================================================

        outside_grid = (
            front_x < 0
            or front_x >= self.width
            or front_y < 0
            or front_y >= self.height
        )

        # =================================================
        # WALL AHEAD
        # =================================================

        wall_ahead = (
            outside_grid
            or (
                front_x,
                front_y
            ) in self.walls
        )

        # =================================================
        # FOOD HERE
        # =================================================

        food_here = (
            tuple(
                self.agent_pos
            )
            in self.food_positions
        )

        # =================================================
        # RETURN PERCEPT
        # =================================================

        return {

            # ---------------------------------------------
            # LAB 02
            # ---------------------------------------------

            'wall_ahead': wall_ahead,

            'food_here': food_here,

            # ---------------------------------------------
            # LAB 03 / LAB 04
            # ---------------------------------------------

            'agent_pos': tuple(
                self.agent_pos
            ),

            'grid_size': (
                self.width,
                self.height
            ),

            'walls': list(
                self.walls
            ),

            'all_food': list(
                self.food_positions
            )
        }

    # =====================================================
    # VALID POSITION
    # =====================================================

    def _valid_position(
        self,
        position
    ):

        x, y = position

        if (
            x < 0
            or x >= self.width
        ):

            return False

        if (
            y < 0
            or y >= self.height
        ):

            return False

        if (
            x,
            y
        ) in self.walls:

            return False

        return True

    # =====================================================
    # EXECUTE ACTION
    # =====================================================

    def execute_action(
        self,
        action
    ):

        self.steps += 1

        old_position = list(
            self.agent_pos
        )

        new_position = list(
            self.agent_pos
        )

        # =================================================
        # LAB 03 / LAB 04 ABSOLUTE MOVEMENT
        # =================================================

        if action == 'MoveUp':

            new_position[1] += 1

            if self._valid_position(
                new_position
            ):

                self.agent_pos = (
                    new_position
                )

            else:

                self.score -= 5

        elif action == 'MoveDown':

            new_position[1] -= 1

            if self._valid_position(
                new_position
            ):

                self.agent_pos = (
                    new_position
                )

            else:

                self.score -= 5

        elif action == 'MoveLeft':

            new_position[0] -= 1

            if self._valid_position(
                new_position
            ):

                self.agent_pos = (
                    new_position
                )

            else:

                self.score -= 5

        elif action == 'MoveRight':

            new_position[0] += 1

            if self._valid_position(
                new_position
            ):

                self.agent_pos = (
                    new_position
                )

            else:

                self.score -= 5

        # =================================================
        # LAB 02 - TURN LEFT
        # =================================================

        elif action == 'Left':

            if self.facing == 'Up':

                self.facing = 'Left'

            elif self.facing == 'Left':

                self.facing = 'Down'

            elif self.facing == 'Down':

                self.facing = 'Right'

            elif self.facing == 'Right':

                self.facing = 'Up'

        # =================================================
        # LAB 02 - TURN RIGHT
        # =================================================

        elif action == 'Right':

            if self.facing == 'Up':

                self.facing = 'Right'

            elif self.facing == 'Right':

                self.facing = 'Down'

            elif self.facing == 'Down':

                self.facing = 'Left'

            elif self.facing == 'Left':

                self.facing = 'Up'

        # =================================================
        # LAB 02 - FORWARD
        # =================================================

        elif action == 'Forward':

            if self.facing == 'Up':

                new_position[1] += 1

            elif self.facing == 'Down':

                new_position[1] -= 1

            elif self.facing == 'Left':

                new_position[0] -= 1

            elif self.facing == 'Right':

                new_position[0] += 1

            if self._valid_position(
                new_position
            ):

                self.agent_pos = (
                    new_position
                )

            else:

                self.score -= 5

        # =================================================
        # SUCK
        # =================================================

        elif action == 'Suck':

            current = tuple(
                self.agent_pos
            )

            if current in self.food_positions:

                self.food_positions.remove(
                    current
                )

                self.score += 20

        # =================================================
        # STAY
        # =================================================

        elif action == 'Stay':

            pass

        # =================================================
        # INVALID ACTION
        # =================================================

        else:

            raise ValueError(
                f"Unknown action: {action}"
            )

        # =================================================
        # TOXIC TRAP
        # =================================================

        current = tuple(
            self.agent_pos
        )

        if current != tuple(
            old_position
        ):

            if current in self.toxic_traps:

                self.score -= 15

        # =================================================
        # OPPONENT MOVEMENT
        # =================================================

        for opponent in self.opponents:

            movement = random.choice(
                [
                    'Up',
                    'Down',
                    'Left',
                    'Right',
                    'Stay'
                ]
            )

            if (
                movement == 'Up'
                and opponent[1] < self.height - 1
            ):

                opponent[1] += 1

            elif (
                movement == 'Down'
                and opponent[1] > 0
            ):

                opponent[1] -= 1

            elif (
                movement == 'Left'
                and opponent[0] > 0
            ):

                opponent[0] -= 1

            elif (
                movement == 'Right'
                and opponent[0] < self.width - 1
            ):

                opponent[0] += 1

            # ---------------------------------------------
            # COLLISION
            # ---------------------------------------------

            if opponent == self.agent_pos:

                self.score -= 50

                self.collision = True

    # =====================================================
    # GAME OVER
    # =====================================================

    def is_done(self):

        return (
            len(
                self.food_positions
            ) == 0

            or self.steps >= 60

            or self.collision
        )


# =========================================================
# GUI
# =========================================================

class GridGameGUI:

    def __init__(
        self,
        root,
        width=12,
        height=12,
        num_food=15,
        num_opponents=0,
        walls=None,
        algorithm='AStar',
        heuristic='manhattan'
    ):

        self.root = root

        self.root.title(
            "IT3012 - Practical 04 - A* Search"
        )

        # =================================================
        # ENVIRONMENT
        # =================================================

        self.env = VisualGridHuntGame(
            width=width,
            height=height,
            num_food=num_food,
            num_opponents=num_opponents,
            custom_walls=walls
        )

        # =================================================
        # SEARCH AGENT
        # =================================================

        from agent import SearchAgent

        self.agent = SearchAgent()

        self.agent.active_algo = (
            algorithm
        )

        self.agent.heuristic_type = (
            heuristic
        )

        # =================================================
        # CANVAS
        # =================================================

        max_canvas_size = 600

        self.cell_size = max(
            20,
            min(
                max_canvas_size // width,
                max_canvas_size // height
            )
        )

        canvas_width = (
            width
            * self.cell_size
        )

        canvas_height = (
            height
            * self.cell_size
        )

        self.canvas = tk.Canvas(
            root,
            width=canvas_width,
            height=canvas_height,
            bg="white"
        )

        self.canvas.pack()

        # =================================================
        # STATUS
        # =================================================

        self.label = tk.Label(
            root,
            text=(
                f"Algorithm: {algorithm} | "
                f"Heuristic: {heuristic} | "
                f"Score: 0 | "
                f"Steps: 0"
            ),
            font=("Arial", 13)
        )

        self.label.pack(
            pady=10
        )

        # =================================================
        # START BUTTON
        # =================================================

        self.btn = tk.Button(
            root,
            text=(
                f"Start {algorithm} "
                f"Simulation"
            ),
            command=self.run_loop,
            font=("Arial", 12)
        )

        self.btn.pack(
            pady=5
        )

        # =================================================
        # DRAW
        # =================================================

        self.draw_grid()

    # =====================================================
    # DRAW GRID
    # =====================================================

    def draw_grid(self):

        self.canvas.delete(
            "all"
        )

        # =================================================
        # CELLS
        # =================================================

        for x in range(
            self.env.width
        ):

            for y in range(
                self.env.height
            ):

                x1 = (
                    x
                    * self.cell_size
                )

                y1 = (
                    self.env.height
                    - 1
                    - y
                ) * self.cell_size

                x2 = (
                    x1
                    + self.cell_size
                )

                y2 = (
                    y1
                    + self.cell_size
                )

                if (
                    x,
                    y
                ) in self.env.walls:

                    fill = "#64748b"

                else:

                    fill = "#f1f5f9"

                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill=fill,
                    outline="#cbd5e1"
                )

        # =================================================
        # FOOD
        # =================================================

        for fx, fy in (
            self.env.food_positions
        ):

            offset = (
                self.cell_size
                * 0.25
            )

            x1 = (
                fx
                * self.cell_size
                + offset
            )

            y1 = (
                self.env.height
                - 1
                - fy
            ) * self.cell_size + offset

            self.canvas.create_oval(
                x1,
                y1,
                x1
                + self.cell_size * 0.5,
                y1
                + self.cell_size * 0.5,
                fill="#f59e0b",
                outline="#d97706"
            )

        # =================================================
        # TRAPS
        # =================================================

        for tx, ty in (
            self.env.toxic_traps
        ):

            offset = (
                self.cell_size
                * 0.2
            )

            x1 = (
                tx
                * self.cell_size
                + offset
            )

            y1 = (
                self.env.height
                - 1
                - ty
            ) * self.cell_size + offset

            self.canvas.create_oval(
                x1,
                y1,
                x1
                + self.cell_size * 0.6,
                y1
                + self.cell_size * 0.6,
                fill="purple",
                outline="#4c1d95"
            )

        # =================================================
        # OPPONENTS
        # =================================================

        for ox, oy in (
            self.env.opponents
        ):

            offset = (
                self.cell_size
                * 0.2
            )

            x1 = (
                ox
                * self.cell_size
                + offset
            )

            y1 = (
                self.env.height
                - 1
                - oy
            ) * self.cell_size + offset

            self.canvas.create_rectangle(
                x1,
                y1,
                x1
                + self.cell_size * 0.6,
                y1
                + self.cell_size * 0.6,
                fill="#990000",
                outline="#7a0000"
            )

        # =================================================
        # AGENT
        # =================================================

        ax, ay = self.env.agent_pos

        offset = (
            self.cell_size
            * 0.15
        )

        x1 = (
            ax
            * self.cell_size
            + offset
        )

        y1 = (
            self.env.height
            - 1
            - ay
        ) * self.cell_size + offset

        self.canvas.create_oval(
            x1,
            y1,
            x1
            + self.cell_size * 0.7,
            y1
            + self.cell_size * 0.7,
            fill="#000066",
            outline="#1e3a8a"
        )

    # =====================================================
    # RUN LOOP
    # =====================================================

    def run_loop(self):

        self.btn.config(
            state="disabled"
        )

        def step():

            if not self.env.is_done():

                # -----------------------------------------
                # SENSE
                # -----------------------------------------

                percept = (
                    self.env.get_percept()
                )

                # -----------------------------------------
                # SEARCH / ACTION
                # -----------------------------------------

                action = (
                    self.agent.sense_and_act(
                        percept
                    )
                )

                # -----------------------------------------
                # EXECUTE
                # -----------------------------------------

                self.env.execute_action(
                    action
                )

                # -----------------------------------------
                # REDRAW
                # -----------------------------------------

                self.draw_grid()

                # -----------------------------------------
                # STATUS
                # -----------------------------------------

                self.label.config(
                    text=(
                        f"Algorithm: "
                        f"{self.agent.active_algo} | "
                        f"Heuristic: "
                        f"{self.agent.heuristic_type} | "
                        f"Score: "
                        f"{self.env.score} | "
                        f"Steps: "
                        f"{self.env.steps} | "
                        f"Action: "
                        f"{action} | "
                        f"Plan: "
                        f"{len(self.agent.plan)}"
                    )
                )

                self.root.after(
                    250,
                    step
                )

            else:

                if self.env.collision:

                    message = (
                        "Collision! "
                        f"Final Score: "
                        f"{self.env.score}"
                    )

                elif (
                    len(
                        self.env.food_positions
                    ) == 0
                ):

                    message = (
                        "Finished! "
                        "All food collected! "
                        f"Score: "
                        f"{self.env.score} | "
                        f"Steps: "
                        f"{self.env.steps}"
                    )

                else:

                    message = (
                        "Stopped after 60 steps. "
                        f"Score: "
                        f"{self.env.score}"
                    )

                self.label.config(
                    text=message
                )

                self.btn.config(
                    state="normal"
                )

        step()


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    # =====================================================
    # WEEK 04 CONFIGURATION
    # =====================================================

    SEARCH_ALGORITHM = 'AStar'

    HEURISTIC = 'manhattan'

    # =====================================================
    # START GUI
    # =====================================================

    app = GridGameGUI(
        root,
        width=12,
        height=12,
        num_food=15,
        num_opponents=0,
        algorithm=SEARCH_ALGORITHM,
        heuristic=HEURISTIC
    )

    root.mainloop()