import logging

from components.pot import Pot
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot
from components.spin_result import SpinResult

logger = logging.getLogger(__name__)
class FruitMachine:
    """ Spins the slots and returns the result """
    def __init__(self, slots:list[Slot], reward_evaluator: RewardEvaluator, pot: Pot):
        self.slots = slots
        self.reward_evaluator = reward_evaluator
        self.pot = pot


    def spin(self) -> SpinResult:
        self.pot.play()
        slot_result = tuple(slot.spin() for slot in self.slots)
        combo = self.reward_evaluator.determine_reward(slot_result)
        reward = combo.reward.calculate(self.pot.balance, self.pot.cost_to_play)
        logger.info("spin colours= %s combo= %s", " | ".join(slot_result), combo.type)
        return SpinResult(slot_result, combo, self.pot.payout(reward))