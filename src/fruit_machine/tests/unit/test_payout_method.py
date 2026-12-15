import unittest
from components.payout_method import PayoutMethod, PercentagePayout, SinglePlayMult

class TestPayoutMethod(unittest.TestCase):
    def test_percentage_payout(self):
        payouts = [
            {"pot": 10000, "cost_to_play": 100, "percentage": 100, "result": 10000},
            {"pot": 12000, "cost_to_play": 50, "percentage": 100, "result": 12000},
            {"pot": 10000, "cost_to_play": 10, "percentage": 50, "result": 5000},
            {"pot": 800, "cost_to_play": 100, "percentage": 20, "result": 160},
            {"pot": 25, "cost_to_play": 100, "percentage": 50, "result": 12},
            {"pot": 40, "cost_to_play": 500, "percentage": 3, "result": 1},
            {"pot": 0, "cost_to_play": 10, "percentage": 100, "result": 0}
        ]

        for states in payouts:
            with self.subTest(states=states):
                self.assertEqual(PercentagePayout(states['percentage']).calculate(states['pot'], states['cost_to_play']), states['result'])


    def test_single_play_mult(self):
        payouts = [
            {"pot": 10000, "cost_to_play": 100, "mult": 5, "result": 500},
            {"pot": 12000, "cost_to_play": 50, "mult": 2, "result": 100},
            {"pot": 10000, "cost_to_play": 10, "mult": 10, "result": 100},
            {"pot": 800, "cost_to_play": 100, "mult": 5, "result": 500},
            {"pot": 25, "cost_to_play": 100, "mult": 30, "result": 3000},
            {"pot": 40, "cost_to_play": 500, "mult": 0, "result": 0},
            {"pot": 0, "cost_to_play": 10, "mult": 1, "result": 10}
        ]

        for states in payouts:
            with self.subTest(states=states):
                self.assertEqual(SinglePlayMult(states['mult']).calculate(states['pot'], states['cost_to_play']), states['result'])