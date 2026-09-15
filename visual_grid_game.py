import random
import tkinter as tk


class VisualGridHuntGame:
    """Pacman-style grid environment for IT3012 practicals."""

    def __init__(
        self,
        width=10,
        height=10,
        num_food=10,
        num_opponents=2,
        custom_walls=None
    ):

        self.width = width
        self.height = height

        # =================================================
        # STARTING POSITION
        # =================================================

        self.agent_pos = [0, 0]

        # Direction used by Lab 02 movement.
        self.facing = 'Right'

        # =================================================
        # WALLS
        # =================================================

        if custom_walls is not None:

            self.walls = set(custom_walls)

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

        while len(self.food_positions) < num_food:

            fx = random.randint(
                0,
                self.width - 1
            )

            fy = random.randint(
                0,
                self.height - 1
            )

            food_pos = (
                fx,
                fy
            )

            if (
                food_pos != (0, 0)
                and food_pos not in self.walls
            ):

                self.food_positions.add(
                    food_pos
                )

        # =================================================
        # OPPONENTS
        # =================================================

        self.opponents = []

        while len(self.opponents) < num_opponents:

            ox = random.randint(
                0,
                self.width - 1
            )

            oy = random.randint(
                0,
                self.height - 1
            )

            opponent_pos = [
                ox,
                oy
            ]

            if (
                tuple(opponent_pos) != (0, 0)
                and tuple(opponent_pos) not in self.walls
                and tuple(opponent_pos) not in self.food_positions
            ):

                self.opponents.append(
                    opponent_pos
                )

        # =================================================
        # TOXIC TRAPS
        # =================================================

        self.toxic_traps = set()

        while len(self.toxic_traps) < 5:

            tx = random.randint(
                0,
                self.width - 1
            )

            ty = random.randint(
                0,
                self.height - 1
            )

            trap_pos = (
                tx,
                ty
            )

            if (
                trap_pos != (0, 0)
                and trap_pos not in self.walls
                and trap_pos not in self.food_positions
                and trap_pos not in [
                    tuple(op)
                    for op in self.opponents
                ]
            ):

                self.toxic_traps.add(
                    trap_pos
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

    def get_percept(self) -> dict:
        """
        Return the agent percept.

        Lab 02 local information:
            wall_ahead
            food_here

        Lab 03 global information:
            agent_pos
            grid_size
            walls
            all_food
        """

        x, y = self.agent_pos

        # =================================================
        # CELL DIRECTLY AHEAD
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
            or (front_x, front_y) in self.walls
        )

        # =================================================
        # FOOD HERE
        # =================================================

        food_here = (
            tuple(self.agent_pos)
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
            # LAB 03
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
    # EXECUTE ACTION
    # =====================================================

    def execute_action(self, action: str):

        self.steps += 1

        old_pos = list(
            self.agent_pos
        )

        new_pos = list(
            self.agent_pos
        )

        # =================================================
        # LAB 03 - ABSOLUTE MOVEMENT
        # =================================================

        # These actions move directly to a neighbouring
        # coordinate without changing the facing direction.

        if action == 'MoveUp':

            new_pos[1] += 1

            if self._valid_position(new_pos):

                self.agent_pos = new_pos

            else:

                self.score -= 5

        elif action == 'MoveDown':

            new_pos[1] -= 1

            if self._valid_position(new_pos):

                self.agent_pos = new_pos

            else:

                self.score -= 5

        elif action == 'MoveLeft':

            new_pos[0] -= 1

            if self._valid_position(new_pos):

                self.agent_pos = new_pos

            else:

                self.score -= 5

        elif action == 'MoveRight':

            new_pos[0] += 1

            if self._valid_position(new_pos):

                self.agent_pos = new_pos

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
        # LAB 02 - MOVE FORWARD
        # =================================================

        elif action == 'Forward':

            if self.facing == 'Up':

                new_pos[1] += 1

            elif self.facing == 'Down':

                new_pos[1] -= 1

            elif self.facing == 'Left':

                new_pos[0] -= 1

            elif self.facing == 'Right':

                new_pos[0] += 1

            if self._valid_position(new_pos):

                self.agent_pos = new_pos

            else:

                self.score -= 5

        # =================================================
        # SUCK FOOD
        # =================================================

        elif action == 'Suck':

            current_pos = tuple(
                self.agent_pos
            )

            if current_pos in self.food_positions:

                self.food_positions.remove(
                    current_pos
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

        current_pos = tuple(
            self.agent_pos
        )

        if current_pos != tuple(old_pos):

            if current_pos in self.toxic_traps:

                self.score -= 15

        # =================================================
        # MOVE OPPONENTS
        # =================================================

        for opponent in self.opponents:

            move = random.choice(
                [
                    'Up',
                    'Down',
                    'Left',
                    'Right',
                    'Stay'
                ]
            )

            if (
                move == 'Up'
                and opponent[1] < self.height - 1
            ):

                opponent[1] += 1

            elif (
                move == 'Down'
                and opponent[1] > 0
            ):

                opponent[1] -= 1

            elif (
                move == 'Left'
                and opponent[0] > 0
            ):

                opponent[0] -= 1

            elif (
                move == 'Right'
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
    # VALID POSITION
    # =====================================================

    def _valid_position(self, position):

        x, y = position

        # Outside grid
        if x < 0 or x >= self.width:

            return False

        if y < 0 or y >= self.height:

            return False

        # Wall
        if (x, y) in self.walls:

            return False

        return True

    # =====================================================
    # GAME OVER
    # =====================================================

    def is_done(self) -> bool:

        return (
            len(self.food_positions) == 0
            or self.steps >= 60
            or self.collision
        )


# =========================================================
# GUI
# =========================================================

class GridGameGUI:
    """Tkinter GUI for IT3012 Practical 03."""

    def __init__(
        self,
        root,
        width=12,
        height=12,
        num_food=15,
        num_opponents=0,
        walls=None,
        algorithm='BFS'
    ):

        self.root = root

        self.root.title(
            "IT3012 - Lab 03 Uninformed Search"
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

        self.agent.active_algo = algorithm

        # =================================================
        # CANVAS
        # =================================================

        max_canvas_dim = 600

        self.cell_size = max(
            20,
            min(
                max_canvas_dim // self.env.width,
                max_canvas_dim // self.env.height
            )
        )

        canvas_width = (
            self.env.width
            * self.cell_size
        )

        canvas_height = (
            self.env.height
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
        # STATUS LABEL
        # =================================================

        self.label = tk.Label(
            root,
            text=(
                f"Algorithm: {algorithm} | "
                f"Score: 0 | "
                f"Steps: 0"
            ),
            font=("Arial", 14)
        )

        self.label.pack(
            pady=10
        )

        # =================================================
        # START BUTTON
        # =================================================

        self.btn = tk.Button(
            root,
            text=f"Start {algorithm} Simulation",
            command=self.run_loop,
            font=("Arial", 12)
        )

        self.btn.pack(
            pady=5
        )

        # =================================================
        # DRAW INITIAL GRID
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
        # GRID AND WALLS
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

                    color = "#64748b"

                else:

                    color = "#f1f5f9"

                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill=color,
                    outline="#cbd5e1"
                )

        # =================================================
        # FOOD
        # =================================================

        for fx, fy in self.env.food_positions:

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
                x1 + self.cell_size * 0.5,
                y1 + self.cell_size * 0.5,
                fill="#f59e0b",
                outline="#d97706"
            )

        # =================================================
        # TOXIC TRAPS
        # =================================================

        for tx, ty in self.env.toxic_traps:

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
                x1 + self.cell_size * 0.6,
                y1 + self.cell_size * 0.6,
                fill="purple",
                outline="#4c1d95"
            )

        # =================================================
        # OPPONENTS
        # =================================================

        for ox, oy in self.env.opponents:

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
                x1 + self.cell_size * 0.6,
                y1 + self.cell_size * 0.6,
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
            x1 + self.cell_size * 0.7,
            y1 + self.cell_size * 0.7,
            fill="#000066",
            outline="#1e3a8a"
        )

    # =====================================================
    # SIMULATION LOOP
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
                # THINK / PLAN / ACT
                # -----------------------------------------

                action = (
                    self.agent.sense_and_act(
                        percept
                    )
                )

                # -----------------------------------------
                # ENVIRONMENT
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
                        f"Score: "
                        f"{self.env.score} | "
                        f"Steps: "
                        f"{self.env.steps} | "
                        f"Action: "
                        f"{action} | "
                        f"Plan remaining: "
                        f"{len(self.agent.plan)}"
                    )
                )

                self.root.after(
                    250,
                    step
                )

            else:

                if self.env.collision:

                    text = (
                        "Collision! Game Over! "
                        f"Final Score: "
                        f"{self.env.score}"
                    )

                elif (
                    len(self.env.food_positions)
                    == 0
                ):

                    text = (
                        "Finished! "
                        "All food collected! "
                        f"Final Score: "
                        f"{self.env.score} | "
                        f"Steps: "
                        f"{self.env.steps}"
                    )

                else:

                    text = (
                        "Stopped after 60 steps. "
                        f"Final Score: "
                        f"{self.env.score}"
                    )

                self.label.config(
                    text=text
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
    # OBSERVATION TASK
    # =====================================================
    #
    # Change this to:
    #
    #     'BFS'
    #     'DFS'
    #     'UCS'
    #
    # and run the program again.
    #
    # =====================================================

    SEARCH_ALGORITHM = 'BFS'

    app = GridGameGUI(
        root,
        width=12,
        height=12,
        num_food=15,
        num_opponents=0,
        algorithm=SEARCH_ALGORITHM
    )

    root.mainloop()