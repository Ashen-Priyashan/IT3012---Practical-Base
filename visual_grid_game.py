import random
import tkinter as tk


class VisualGridHuntGame:
    """Pacman-style grid environment for IT3012 practicals."""

    def __init__(self, width=10, height=10, num_food=10, num_opponents=2, custom_walls=None):
        self.width = width
        self.height = height

        # Starting position
        self.agent_pos = [0, 0]

        # Direction the agent is facing
        self.facing = 'Right'

        # Walls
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

        # Food
        self.food_positions = set()

        while len(self.food_positions) < num_food:
            fx = random.randint(0, self.width - 1)
            fy = random.randint(0, self.height - 1)

            food_pos = (fx, fy)

            if (
                food_pos != (0, 0)
                and food_pos not in self.walls
            ):
                self.food_positions.add(food_pos)

        # Opponents
        self.opponents = []

        while len(self.opponents) < num_opponents:
            ox = random.randint(0, self.width - 1)
            oy = random.randint(0, self.height - 1)

            opponent_pos = [ox, oy]

            if (
                tuple(opponent_pos) != (0, 0)
                and tuple(opponent_pos) not in self.walls
                and tuple(opponent_pos) not in self.food_positions
            ):
                self.opponents.append(opponent_pos)

        # Toxic traps from Lab 01
        self.toxic_traps = set()

        while len(self.toxic_traps) < 5:
            tx = random.randint(0, self.width - 1)
            ty = random.randint(0, self.height - 1)

            trap_pos = (tx, ty)

            if (
                trap_pos != (0, 0)
                and trap_pos not in self.walls
                and trap_pos not in self.food_positions
                and trap_pos not in [tuple(op) for op in self.opponents]
            ):
                self.toxic_traps.add(trap_pos)

        self.score = 0
        self.steps = 0
        self.collision = False

    def get_percept(self) -> dict:
        """
        Lab 02:
        The agent no longer receives its global position.

        It only receives local information:
        - Is there a wall directly ahead?
        - Is there food at the current position?
        """

        x, y = self.agent_pos

        # Find the cell directly in front of the agent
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

        # Check if the cell ahead is outside the grid
        outside_grid = (
            front_x < 0
            or front_x >= self.width
            or front_y < 0
            or front_y >= self.height
        )

        # Check if there is a wall ahead
        wall_ahead = (
            outside_grid
            or (front_x, front_y) in self.walls
        )

        # Check if food is at the current position
        food_here = tuple(self.agent_pos) in self.food_positions

        return {
            'wall_ahead': wall_ahead,
            'food_here': food_here
        }

    def execute_action(self, action: str):
        self.steps += 1

        old_pos = list(self.agent_pos)
        new_pos = list(self.agent_pos)

        # -----------------------------------
        # TURN LEFT
        # -----------------------------------
        if action == 'Left':

            if self.facing == 'Up':
                self.facing = 'Left'

            elif self.facing == 'Left':
                self.facing = 'Down'

            elif self.facing == 'Down':
                self.facing = 'Right'

            elif self.facing == 'Right':
                self.facing = 'Up'

        # -----------------------------------
        # TURN RIGHT
        # -----------------------------------
        elif action == 'Right':

            if self.facing == 'Up':
                self.facing = 'Right'

            elif self.facing == 'Right':
                self.facing = 'Down'

            elif self.facing == 'Down':
                self.facing = 'Left'

            elif self.facing == 'Left':
                self.facing = 'Up'

        # -----------------------------------
        # MOVE FORWARD
        # -----------------------------------
        elif action == 'Forward':

            if self.facing == 'Up':
                new_pos[1] += 1

            elif self.facing == 'Down':
                new_pos[1] -= 1

            elif self.facing == 'Left':
                new_pos[0] -= 1

            elif self.facing == 'Right':
                new_pos[0] += 1

            # Check grid boundary
            if (
                new_pos[0] < 0
                or new_pos[0] >= self.width
                or new_pos[1] < 0
                or new_pos[1] >= self.height
            ):
                self.score -= 5

            # Check wall
            elif tuple(new_pos) in self.walls:
                self.score -= 5

            else:
                self.agent_pos = new_pos

        # -----------------------------------
        # SUCK FOOD
        # -----------------------------------
        elif action == 'Suck':

            current_pos = tuple(self.agent_pos)

            if current_pos in self.food_positions:
                self.food_positions.remove(current_pos)
                self.score += 20

        # -----------------------------------
        # TOXIC TRAP
        # -----------------------------------
        current_pos = tuple(self.agent_pos)

        # Only penalize when the agent enters a trap
        if current_pos != tuple(old_pos):
            if current_pos in self.toxic_traps:
                self.score -= 15

        # -----------------------------------
        # MOVE OPPONENTS
        # -----------------------------------
        for opponent in self.opponents:

            move = random.choice([
                'Up',
                'Down',
                'Left',
                'Right',
                'Stay'
            ])

            if move == 'Up' and opponent[1] < self.height - 1:
                opponent[1] += 1

            elif move == 'Down' and opponent[1] > 0:
                opponent[1] -= 1

            elif move == 'Left' and opponent[0] > 0:
                opponent[0] -= 1

            elif move == 'Right' and opponent[0] < self.width - 1:
                opponent[0] += 1

            # Check collision
            if opponent == self.agent_pos:
                self.score -= 50
                self.collision = True

    def is_done(self) -> bool:
        return (
            len(self.food_positions) == 0
            or self.steps >= 60
            or self.collision
        )


class GridGameGUI:
    """Tkinter GUI for the grid environment."""

    def __init__(
        self,
        root,
        width=12,
        height=12,
        num_food=15,
        num_opponents=0,
        walls=None
    ):
        self.root = root

        self.root.title(
            "IT3012 - Lab 02 Intelligent Agent"
        )

        self.env = VisualGridHuntGame(
            width=width,
            height=height,
            num_food=num_food,
            num_opponents=num_opponents,
            custom_walls=walls
        )

        # Calculate cell size
        max_canvas_dim = 600

        self.cell_size = max(
            20,
            min(
                max_canvas_dim // self.env.width,
                max_canvas_dim // self.env.height
            )
        )

        canvas_width = self.env.width * self.cell_size
        canvas_height = self.env.height * self.cell_size

        self.canvas = tk.Canvas(
            root,
            width=canvas_width,
            height=canvas_height,
            bg="white"
        )

        self.canvas.pack()

        self.label = tk.Label(
            root,
            text="Score: 0 | Steps: 0",
            font=("Arial", 14)
        )

        self.label.pack(pady=10)

        self.btn = tk.Button(
            root,
            text="Start Simulation",
            command=self.run_loop,
            font=("Arial", 12)
        )

        self.btn.pack(pady=5)

        self.draw_grid()

    def draw_grid(self):
        self.canvas.delete("all")

        # -----------------------------------
        # DRAW GRID AND WALLS
        # -----------------------------------
        for x in range(self.env.width):

            for y in range(self.env.height):

                x1 = x * self.cell_size
                y1 = (
                    self.env.height - 1 - y
                ) * self.cell_size

                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                if (x, y) in self.env.walls:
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

        # -----------------------------------
        # DRAW FOOD
        # -----------------------------------
        for fx, fy in self.env.food_positions:

            offset = self.cell_size * 0.25

            x1 = fx * self.cell_size + offset
            y1 = (
                self.env.height - 1 - fy
            ) * self.cell_size + offset

            self.canvas.create_oval(
                x1,
                y1,
                x1 + self.cell_size * 0.5,
                y1 + self.cell_size * 0.5,
                fill="#f59e0b",
                outline="#d97706"
            )

        # -----------------------------------
        # DRAW TOXIC TRAPS
        # -----------------------------------
        for tx, ty in self.env.toxic_traps:

            offset = self.cell_size * 0.2

            x1 = tx * self.cell_size + offset
            y1 = (
                self.env.height - 1 - ty
            ) * self.cell_size + offset

            self.canvas.create_oval(
                x1,
                y1,
                x1 + self.cell_size * 0.6,
                y1 + self.cell_size * 0.6,
                fill="purple",
                outline="#4c1d95"
            )

        # -----------------------------------
        # DRAW OPPONENTS
        # -----------------------------------
        for ox, oy in self.env.opponents:

            offset = self.cell_size * 0.2

            x1 = ox * self.cell_size + offset
            y1 = (
                self.env.height - 1 - oy
            ) * self.cell_size + offset

            self.canvas.create_rectangle(
                x1,
                y1,
                x1 + self.cell_size * 0.6,
                y1 + self.cell_size * 0.6,
                fill="#990000",
                outline="#7a0000"
            )

        # -----------------------------------
        # DRAW AGENT
        # -----------------------------------
        ax, ay = self.env.agent_pos

        offset = self.cell_size * 0.15

        x1 = ax * self.cell_size + offset
        y1 = (
            self.env.height - 1 - ay
        ) * self.cell_size + offset

        self.canvas.create_oval(
            x1,
            y1,
            x1 + self.cell_size * 0.7,
            y1 + self.cell_size * 0.7,
            fill="#000066",
            outline="#1e3a8a"
        )

    def run_loop(self):

        self.btn.config(
            state="disabled"
        )

        def step():

            if not self.env.is_done():

                # Random action for GUI demonstration
                action = random.choice([
                    'Forward',
                    'Left',
                    'Right'
                ])

                self.env.execute_action(action)

                self.draw_grid()

                self.label.config(
                    text=(
                        f"Score: {self.env.score} | "
                        f"Steps: {self.env.steps} | "
                        f"Action: {action} | "
                        f"Facing: {self.env.facing}"
                    )
                )

                self.root.after(
                    250,
                    step
                )

            else:

                if self.env.collision:
                    text = (
                        f"Collision! Game Over! "
                        f"Final Score: {self.env.score}"
                    )
                else:
                    text = (
                        f"Finished! "
                        f"Final Score: {self.env.score}"
                    )

                self.label.config(text=text)

                self.btn.config(
                    state="normal"
                )

        step()


if __name__ == "__main__":

    root = tk.Tk()

    app = GridGameGUI(
        root,
        width=12,
        height=12,
        num_food=15,
        num_opponents=0
    )

    root.mainloop()