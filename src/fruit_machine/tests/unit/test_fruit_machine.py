import random
import unittest

from components.fruit_machine import FruitMachine
from components.slot import Slot

def preset_slot(colour:str) -> Slot:
    '''Creates a slot with only one option, to allow for set inputs in tests'''
    return Slot([colour], random.Random())

class TestSlotMachine(unittest.TestCase):
    def test_spin_jackpot_identified(self):
        slots = [preset_slot("Yellow") for _ in range(4)]
        result = FruitMachine(slots).spin()
        self.assertEqual(result[0], ("Yellow", "Yellow", "Yellow", "Yellow"))
        self.assertTrue(result[1])

    def test_spin_loss_identified(self):
        slots = [preset_slot("Yellow"), preset_slot("Black"), preset_slot("Black"), preset_slot("Black")]
        result = FruitMachine(slots).spin()
        self.assertEqual(result[0], ("Yellow", "Black", "Black", "Black"))
        self.assertFalse(result[1])

if __name__ == "__main__":
    unittest.main()