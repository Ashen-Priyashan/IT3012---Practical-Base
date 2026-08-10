from visual_grid_game import VisualGridHuntGame
from agent import SimpleReflexAgent, ModelBasedAgent


def run_simulation(agent):

    env = VisualGridHuntGame(
        width=12,
        height=12,
        num_food=15,
        num_opponents=0
    )

    print("======================================")
    print("IT3012 Lab 02 - Intelligent Agent")
    print("======================================")

    print(
        "Agent:",
        agent.__class__.__name__
    )

    print()

    while not env.is_done():

        # Sensor
        percept = env.get_percept()

        # Agent decides what to do
        action = agent.sense_and_act(percept)

        # Environment executes the action
        env.execute_action(action)

        print(
            f"Percept: {percept} | "
            f"Action: {action} | "
            f"Score: {env.score} | "
            f"Steps: {env.steps}"
        )

    print()
    print("======================================")
    print("Game Over")
    print("Final Score:", env.score)
    print("Total Steps:", env.steps)
    print("======================================")


if __name__ == "__main__":

    # -----------------------------------
    # TEST SIMPLE REFLEX AGENT
    # -----------------------------------

    print("\nRunning Simple Reflex Agent...\n")

    simple_agent = SimpleReflexAgent()

    run_simulation(simple_agent)

    # -----------------------------------
    # TEST MODEL-BASED AGENT
    # -----------------------------------

    print("\n\nRunning Model-Based Agent...\n")

    model_agent = ModelBasedAgent()

    run_simulation(model_agent)