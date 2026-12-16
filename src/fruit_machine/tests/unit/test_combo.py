import unittest
from components.combo import Combo, JackPot, FullHouse, SmallPrize, Miss

class TestCombo(unittest.TestCase):
    def test_jackpot_success(self):
        jackpots = [
            ("Yellow", "Yellow", "Yellow", "Yellow"),
            ("Black", "Black", "Black", "Black"),
            ("Green", "Green", "Green", "Green"),
            (["Yellow"]),
            ("Blue", "Blue","Blue"),
            ("A", "A"),
            ("Beige", "Beige", "Beige", "Beige", "Beige", "Beige", "Beige", "Beige")
        ]

        for colours in jackpots:
            with self.subTest(colours = colours):
                self.assertTrue(JackPot().evaluate(colours))

    def test_jackpot_miss(self):
        misses = [
            ("Yellow", "Black", "Yellow", "Yellow"),
            ("Black", "Black", "Black", "Green"),
            ("Black", "Yellow", "White", "Green"),
            ("Black", "black"),
            ("Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "Blue", "White")
        ]

        for colours in misses:
            with self.subTest(colours = colours):
                self.assertFalse(JackPot().evaluate(colours))


    def test_fullhouse_success(self):
        fullhouses = [
            ("Yellow", "Black", "Green", "White"),
            ("White", "Green", "Black", "Yellow"),
            ("Black", "Yellow", "White", "Green"),
            (["Blue"]),
            ("Red", "Pink", "Purple", "pink"),
            ("A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L")
        ]

        for colours in fullhouses:
            with self.subTest(colours = colours):
                self.assertTrue(FullHouse().evaluate(colours))

    def test_fullhouse_miss(self):
        misses = [
            ("Yellow", "Black", "Black", "White"),
            ("White", "White", "Black", "Yellow"),
            ("Green", "Yellow", "White", "Green"),
            ("A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "B"),
            ("Green", "green", "Green")
        ]

        for colours in misses:
            with self.subTest(colours = colours):
                self.assertFalse(FullHouse().evaluate(colours))


    def test_smallprize_success(self):
        smallprizes = [
            {'k': 2, "colours": ("Yellow", "Black", "Black", "White")},
            {'k': 2, "colours": ("Yellow", "Black", "Black", "White")},
            {'k': 2, "colours": ("White", "White", "Black", "Yellow")},
            {'k': 2, "colours": ("Green", "Yellow", "Green", "Green")},
            {'k': 2, "colours": ("Yellow", "Black", "Black", "White")},
            {'k': 2, "colours": ("Yellow", "Black", "Black")},
            {'k': 3, "colours": ("Yellow", "Black", "Black", "Black")},
            {'k': 6, "colours": ("Yellow", "Black", "Black", "Black", "Black", "Black", "Black", "Yellow")},
        ]

        for state in smallprizes:
            with self.subTest(state = state):
                self.assertTrue(SmallPrize(state['k']).evaluate(state['colours']))


    def test_smallprize_miss(self):
        misses = [
            {'k': 2, "colours": ("Green", "Black", "Green", "White")},
            {'k': 2, "colours": ("White", "Yellow", "Black", "Yellow")},
            {'k': 2, "colours": ("Green", "Yellow", "White", "Green")},
            {'k': 3, "colours": ("Green", "Yellow", "Green", "Green")},
            {'k': 3, "colours": ("Yellow", "Black", "Black")},
            {'k': 9, "colours": ("Yellow", "Black", "Black", "Black", "Black", "Black", "Black", "Black", "Black", "Green")},
            {'k': 3, "colours": ("Yellow", "Black", "black", "Black")},
            {'k': 4, "colours": ("Blue", "Blue", "Blue", "Red", "Blue", "Blue", "Blue", "Orange")},
        ]

        for state in misses:
            with self.subTest(state = state):
                self.assertFalse(SmallPrize(state['k']).evaluate(state['colours']))