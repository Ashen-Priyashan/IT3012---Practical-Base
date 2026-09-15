from visual_grid_game import VisualGridHuntGame
from agent import SearchAgent


# =========================================================
# IT3012 - PRACTICAL 04
# INFORMED SEARCH
# =========================================================


def run_simulation(
    algorithm='AStar',
    heuristic='manhattan',
    width=12,
    height=12,
    num_food=15
):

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
    # CREATE AGENT
    # =====================================================

    agent = SearchAgent()

    agent.active_algo = algorithm

    agent.heuristic_type = heuristic

    # =====================================================
    # HEADER
    # =====================================================

    print(
        "=========================================="
    )

    print(
        "IT3012 Practical 04 - Informed Search"
    )

    print(
        "=========================================="
    )

    print(
        f"Algorithm : {agent.active_algo}"
    )

    print(
        f"Heuristic : {agent.heuristic_type}"
    )

    print()

    # =====================================================
    # SIMULATION
    # =====================================================

    while not env.is_done():

        # -----------------------------------------------
        # PERCEPT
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
            f"Food: {len(env.food_positions)} | "
            f"Score: {env.score} | "
            f"Steps: {env.steps} | "
            f"Plan remaining: {len(agent.plan)}"
        )

    # =====================================================
    # RESULTS
    # =====================================================

    print()

    print(
        "=========================================="
    )

    print(
        "SIMULATION COMPLETE"
    )

    print(
        "=========================================="
    )

    print(
        f"Algorithm       : {agent.active_algo}"
    )

    print(
        f"Heuristic       : {agent.heuristic_type}"
    )

    print(
        f"Final Score     : {env.score}"
    )

    print(
        f"Total Steps     : {env.steps}"
    )

    print(
        f"Food Remaining  : {len(env.food_positions)}"
    )

    print(
        "========================================="
    )


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    # =====================================================
    # CHANGE THESE TO COMPARE
    # =====================================================

    ACTIVE_ALGORITHM = 'AStar'

    ACTIVE_HEURISTIC = 'manhattan'

    # =====================================================
    # RUN
    # =====================================================

    run_simulation(
        algorithm=ACTIVE_ALGORITHM,
        heuristic=ACTIVE_HEURISTIC,
        width=12,
        height=12,
        num_food=15
    )