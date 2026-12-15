import unittest
from components.reward_evaluator import RewardEvaluator
from components.combo import Combo, JackPot, FullHouse, SmallPrize, Miss

COMBOS = [JackPot(), FullHouse(), SmallPrize(), Miss()]

class TestRewardEvaluator(unittest.TestCase):
    def test_jackpot_identified(self):
        jackpots = [
            ("Yellow", "Yellow", "Yellow", "Yellow"),
            ("Black", "Black", "Black", "Black"),
            ("Green", "Green", "Green", "Green")
        ]
        evaluator = RewardEvaluator(COMBOS)
        for colours in jackpots:
            with self.subTest(colours=colours):
                self.assertIsInstance(evaluator.determine_reward(colours), JackPot)


    def test_fullhouse_identified(self):
        fullhouses = [
            ("Yellow", "Black", "Green", "White"),
            ("White", "Green", "Black", "Yellow"),
            ("Black", "Yellow", "White", "Green")
        ]
        evaluator = RewardEvaluator(COMBOS)
        for colours in fullhouses:
            with self.subTest(colours=colours):
                self.assertIsInstance(evaluator.determine_reward(colours), FullHouse)

    def test_smallprize_identified(self):
        smallprizes = [
            ("Yellow", "Black", "Black", "White"),
            ("White", "White", "Black", "Yellow"),
            ("Green", "Yellow", "Green", "Green")
        ]
        evaluator = RewardEvaluator(COMBOS)
        for colours in smallprizes:
            with self.subTest(colours=colours):
                self.assertIsInstance(evaluator.determine_reward(colours), SmallPrize)

    def test_miss_identified(self):
        misses = [
            ("Green", "Black", "Green", "White"),
            ("White", "Yellow", "Black", "Yellow"),
            ("Green", "Yellow", "White", "Green")
        ]
        evaluator = RewardEvaluator(COMBOS)
        for colours in misses:
            with self.subTest(colours=colours):
                self.assertIsInstance(evaluator.determine_reward(colours), Miss)