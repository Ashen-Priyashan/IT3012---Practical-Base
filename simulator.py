from visual_grid_game import VisualGridHuntGame
from agent import SearchAgent


# =========================================================
# IT3012 PRACTICAL 03
# UNINFORMED SEARCH SIMULATOR
# =========================================================


def run_simulation(
    algorithm='BFS',
    width=12,
    height=12,
    num_food=15
):
    """
    Run the SearchAgent without the Tkinter GUI.
    """

    # =====================================================
    # CREATE ENVIRONMENT
    # =====================================================

    env = VisualGridHuntGame(
        width=width,
        height=height,
        num_food=num_food,
        num_opponents=0
    )

    # =====================================================
    # CREATE SEARCH AGENT
    # =====================================================

    agent = SearchAgent()

    agent.active_algo = algorithm

    # =====================================================
    # HEADER
    # =====================================================

    print("======================================")
    print("IT3012 Lab 03 - Uninformed Search")
    print("======================================")

    print(
        "Agent:",
        agent.__class__.__name__
    )

    print(
        "Algorithm:",
        agent.active_algo
    )

    print()

    # =====================================================
    # SIMULATION
    # =====================================================

    while not env.is_done():

        # -----------------------------------------------
        # SENSOR
        # -----------------------------------------------

        percept = (
            env.get_percept()
        )

        # -----------------------------------------------
        # AGENT
        # -----------------------------------------------

        action = (
            agent.sense_and_act(
                percept
            )
        )

        # -----------------------------------------------
        # ENVIRONMENT
        # -----------------------------------------------

        env.execute_action(
            action
        )

        # -----------------------------------------------
        # OUTPUT
        # -----------------------------------------------

        print(
            f"Position: {env.agent_pos} | "
            f"Action: {action} | "
            f"Remaining food: "
            f"{len(env.food_positions)} | "
            f"Score: {env.score} | "
            f"Steps: {env.steps} | "
            f"Plan remaining: "
            f"{len(agent.plan)}"
        )

    # =====================================================
    # FINAL RESULTS
    # =====================================================

    print()

    print("======================================")
    print("Game Over")
    print("======================================")

    print(
        "Algorithm:",
        agent.active_algo
    )

    print(
        "Final Score:",
        env.score
    )

    print(
        "Total Steps:",
        env.steps
    )

    print(
        "Food Remaining:",
        len(env.food_positions)
    )

    print("======================================")


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    # =====================================================
    # OBSERVATION TASK
    # =====================================================
    #
    # Change this value to:
    #
    #     'BFS'
    #     'DFS'
    #     'UCS'
    #
    # to compare the algorithms.
    #
    # =====================================================

    ACTIVE_ALGORITHM = 'BFS'

    run_simulation(
        algorithm=ACTIVE_ALGORITHM,
        width=12,
        height=12,
        num_food=15
    )