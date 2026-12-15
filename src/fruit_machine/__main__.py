import random

from components.combo import JackPot, FullHouse, SmallPrize, Miss
from components.fruit_machine import FruitMachine
from components.pot import Pot
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot

COLOURS = ["Black", "White", "Green", "Yellow"]
COMBOS = [JackPot(), FullHouse(), SmallPrize(), Miss()]

def main() -> None:
    rng = random.Random()
    slots = [Slot(COLOURS, rng) for _ in range(4)]
    machine = FruitMachine(slots, RewardEvaluator(COMBOS), Pot())

    print("Machine Balance is: ", machine.pot.balance, "Accumulated Free Spins: ", machine.pot.free_spins)
    while input("Enter q to quit or anything else to spin: ").strip().lower() != "q":
        result = machine.spin()
        print()
        print(" | ".join(result.colours))
        print(result.combo.type)
        print(f"Cash Paid Out: {result.reward.cash}, Free Spins Earned: {result.reward.free_spins}")
        print()
        print("Machine Balance is: ", machine.pot.balance, "Accumulated Free Spins: ", machine.pot.free_spins)

if __name__ == "__main__":
    main()