from components.pot import Pot
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot
from components.spin_result import SpinResult

class FruitMachine:
    """ Spins the slots and returns the result """
    def __init__(self, slots:list[Slot], reward_evaluator: RewardEvaluator, pot: Pot):
        self.slots = slots
        self.reward_evaluator = reward_evaluator
        self.pot = pot


    def spin(self) -> tuple[tuple[str], bool]:
        self.pot.play()
        slot_result = tuple(slot.spin() for slot in self.slots)
        combo = self.reward_evaluator.determine_reward(slot_result)
        reward = combo.reward.calculate(self.pot.balance, self.pot.cost_to_play)
        return SpinResult(slot_result, combo, self.pot.payout(reward))