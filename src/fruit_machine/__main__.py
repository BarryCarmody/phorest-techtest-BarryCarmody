import random

from components.fruit_machine import FruitMachine
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot

COLOURS = ["Black", "White", "Green", "Yellow"]

def main() -> None:
    rng = random.Random()
    slots = [Slot(COLOURS, rng) for _ in range(4)]
    machine = FruitMachine(slots, RewardEvaluator())

    while input("Enter q to quit or anything else to spin: ").strip().lower() != "q":
        result = machine.spin()
        print(" ".join(result.colours))
        print("Winner" if result.is_jackpot else "Loser")


if __name__ == "__main__":
    main()