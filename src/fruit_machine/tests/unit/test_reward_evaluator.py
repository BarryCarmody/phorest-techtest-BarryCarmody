import unittest
from components.reward_evaluator import RewardEvaluator

class TestRewardEvaluator(unittest.TestCase):
    def test_jackpot_identified(self):
        jackpots = [
            ("Yellow", "Yellow", "Yellow", "Yellow"),
            ("Black", "Black", "Black", "Black"),
            ("Green", "Green", "Green", "Green")
        ]
        evaluator = RewardEvaluator()
        for colours in jackpots:
            with self.subTest(colours=colours):
                self.assertTrue(evaluator.is_jackpot(colours))

    def test_miss_identified(self):
        misses = [
            ("Yellow", "Black", "White", "Green"),
            ("Black", "Green", "Black", "Black"),
            ("Black", "Green", "Black", "Green"),
            ("White", "White", "White", "Black")
        ]
        evaluator = RewardEvaluator()
        for colours in misses:
            with self.subTest(colours=colours):
                self.assertFalse(evaluator.is_jackpot(colours))