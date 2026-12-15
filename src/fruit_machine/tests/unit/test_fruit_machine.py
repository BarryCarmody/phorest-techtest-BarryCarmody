import random
import unittest

from components.fruit_machine import FruitMachine
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot
from components.spin_result import SpinResult

def preset_slot(colour:str) -> Slot:
    '''Creates a slot with only one option, to allow for set inputs in tests'''
    return Slot([colour], random.Random())

class TestSlotMachine(unittest.TestCase):
    def test_spin_jackpot_identified(self):
        slots = [preset_slot("Yellow") for _ in range(4)]
        result = FruitMachine(slots, RewardEvaluator()).spin()
        self.assertEqual(result.colours, ("Yellow", "Yellow", "Yellow", "Yellow"))
        self.assertTrue(result.is_jackpot)

    def test_spin_loss_identified(self):
        slots = [preset_slot("Yellow"), preset_slot("Black"), preset_slot("Black"), preset_slot("Black")]
        result = FruitMachine(slots, RewardEvaluator()).spin()
        self.assertEqual(result.colours, ("Yellow", "Black", "Black", "Black"))
        self.assertFalse(result.is_jackpot)

if __name__ == "__main__":
    unittest.main()