
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot
from components.spin_result import SpinResult

class FruitMachine:
    """ Spins the slots and returns the result"""
    def __init__(self, slots:list[Slot], reward_evaluator: RewardEvaluator):
        self.slots = slots
        self.reward_evaluator = reward_evaluator


    def spin(self) -> tuple[tuple[str], bool]:
        slot_result = tuple(slot.spin() for slot in self.slots)
        return SpinResult(slot_result, self.reward_evaluator.is_jackpot(slot_result))