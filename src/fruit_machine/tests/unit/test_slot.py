import random
import unittest

from components.slot import Slot

COLOURS = ["Black", "White", "Green", "Yellow"]

class TestSlot(unittest.TestCase):
    def test_valid_spin_values(self):
        slot = Slot(COLOURS, random.Random(1))
        for _ in range(50):
            self.assertIn(slot.spin(), COLOURS)


    def test_variable_colour_input(self):
        colours = ["Pink", "red", "A", "Piano", "Orange", "Lime", "pink"]
        slot = Slot(colours, random.Random(2))
        for _ in range(50):
            self.assertIn(slot.spin(), colours)