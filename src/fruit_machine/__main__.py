import argparse
import random
import logging

from components.combo import JackPot, FullHouse, SmallPrize, Miss
from components.fruit_machine import FruitMachine
from components.pot import Pot
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot

logger = logging.getLogger(__name__)

def configure_logging(level: str = "INFO", log_file: str = "logs/fruit_machine.log") -> None:
    logging.basicConfig(
        level = level,
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
        handlers=[logging.FileHandler(log_file)]
    )

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fruit Machine")
    parser.add_argument("--slots", type=int, default=4)
    parser.add_argument("--k", type=int, default=2)
    parser.add_argument("--colours", nargs="+", default=["Black", "White", "Green", "Yellow"])
    return parser.parse_args()

def build_machine(num_slots: int, colours: list[str], required_adjacent: int) -> FruitMachine:
    logger.info("Fruit Machine created num_slots= %d k =%d colours= %s ", num_slots, required_adjacent, ', '.join(colours))
    rng = random.Random()
    slots = [Slot(colours, rng) for _ in range(num_slots)]
    combos = [JackPot(), FullHouse(), SmallPrize(required_adjacent), Miss()]
    return FruitMachine(slots, RewardEvaluator(combos), Pot())

def main() -> None:
    configure_logging()
    args = parse_args()
    if args.slots < 3:
        raise ValueError("Need at least 3 slots")

    if len(args.colours) < 2:
        raise ValueError("Need at least 2 colours")

    if len(args.colours) != len(set(args.colours)):
        raise ValueError("No duplicate colours allowed")

    if args.k < 2:
        raise ValueError("k needs to be at least 2")
    machine = build_machine(args.slots, args.colours, args.k)

    print("Machine Balance is: ", machine.pot.balance, "Accumulated Free Spins: ", machine.pot.free_spins)
    while input("Enter q to quit or anything else to spin: ").strip().lower() != "q":
        result = machine.spin()
        print()
        print(" | ".join(result.colours))
        print(result.combo.type)
        print(f"Cash Paid Out: {result.reward.cash}, Free Spins Earned: {result.reward.free_spins}")
        print()
        print("Machine Balance is: ", machine.pot.balance, "Accumulated Free Spins: ", machine.pot.free_spins)

    print("\nExiting Fruit Machine")

if __name__ == "__main__":
    main()