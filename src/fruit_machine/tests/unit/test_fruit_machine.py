import random
import unittest

from components.combo import JackPot, FullHouse, SmallPrize, Miss
from components.fruit_machine import FruitMachine
from components.pot import Pot
from components.reward_evaluator import RewardEvaluator
from components.slot import Slot


COMBOS = [JackPot(), FullHouse(), SmallPrize(), Miss()]

def preset_slot(colour:str) -> Slot:
    '''Creates a slot with only one option, to allow for set inputs in tests'''
    return Slot([colour], random.Random())

class TestSlotMachine(unittest.TestCase):
    def test_spin_jackpot_identified(self):
        slots = [preset_slot("Yellow") for _ in range(4)]
        result = FruitMachine(slots, RewardEvaluator(COMBOS), Pot()).spin()
        self.assertEqual(result.colours, ("Yellow", "Yellow", "Yellow", "Yellow"))
        self.assertIsInstance(result.combo, JackPot)

    def test_spin_fullhouse_identified(self):
        slots = [preset_slot("Yellow"), preset_slot("Black"), preset_slot("Green"), preset_slot("White")]
        result = FruitMachine(slots, RewardEvaluator(COMBOS), Pot()).spin()
        self.assertEqual(result.colours, ("Yellow", "Black", "Green", "White"))
        self.assertIsInstance(result.combo, FullHouse)

    def test_spin_smallprize_identified(self):
        slots = [preset_slot("Yellow"), preset_slot("Black"), preset_slot("Black"), preset_slot("White")]
        result = FruitMachine(slots, RewardEvaluator(COMBOS), Pot()).spin()
        self.assertEqual(result.colours, ("Yellow", "Black", "Black", "White"))
        self.assertIsInstance(result.combo, SmallPrize)

    def test_spin_miss_identified(self):
        slots = [preset_slot("Yellow"), preset_slot("Black"), preset_slot("Yellow"), preset_slot("Black")]
        result = FruitMachine(slots, RewardEvaluator(COMBOS), Pot()).spin()
        self.assertEqual(result.colours, ("Yellow", "Black", "Yellow", "Black"))
        self.assertIsInstance(result.combo, Miss)

if __name__ == "__main__":
    unittest.main()