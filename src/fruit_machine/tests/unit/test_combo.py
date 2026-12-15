import unittest
from components.combo import Combo, JackPot, FullHouse, SmallPrize, Miss

class TestCombo(unittest.TestCase):
    def test_jackpot_success(self):
        jackpots = [
            ("Yellow", "Yellow", "Yellow", "Yellow"),
            ("Black", "Black", "Black", "Black"),
            ("Green", "Green", "Green", "Green")
        ]

        for colours in jackpots:
            with self.subTest(colours = colours):
                self.assertTrue(JackPot().evaluate(colours))

    def test_jackpot_miss(self):
        misses = [
            ("Yellow", "Black", "Yellow", "Yellow"),
            ("Black", "Black", "Black", "Green"),
            ("Black", "Yellow", "White", "Green")
        ]

        for colours in misses:
            with self.subTest(colours = colours):
                self.assertFalse(JackPot().evaluate(colours))


    def test_fullhouse_success(self):
        fullhouses = [
            ("Yellow", "Black", "Green", "White"),
            ("White", "Green", "Black", "Yellow"),
            ("Black", "Yellow", "White", "Green")
        ]

        for colours in fullhouses:
            with self.subTest(colours = colours):
                self.assertTrue(FullHouse().evaluate(colours))

    def test_fullhouse_miss(self):
        misses = [
            ("Yellow", "Black", "Black", "White"),
            ("White", "White", "Black", "Yellow"),
            ("Green", "Yellow", "White", "Green")
        ]

        for colours in misses:
            with self.subTest(colours = colours):
                self.assertFalse(FullHouse().evaluate(colours))


    def test_smallprize_success(self):
        smallprizes = [
            ("Yellow", "Black", "Black", "White"),
            ("White", "White", "Black", "Yellow"),
            ("Green", "Yellow", "Green", "Green")
        ]

        for colours in smallprizes:
            with self.subTest(colours = colours):
                self.assertTrue(SmallPrize().evaluate(colours))


    def test_smallprize_miss(self):
        misses = [
            ("Green", "Black", "Green", "White"),
            ("White", "Yellow", "Black", "Yellow"),
            ("Green", "Yellow", "White", "Green")
        ]

        for colours in misses:
            with self.subTest(colours = colours):
                self.assertFalse(SmallPrize().evaluate(colours))