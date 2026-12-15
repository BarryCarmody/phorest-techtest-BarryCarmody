import unittest
from components.pot import Pot

class TestPot(unittest.TestCase):
    def test_play(self):
        states = [
            {"balance": 10000, "cost_to_play": 100, "free_spins": 0, "final_balance": 10100, "final_free_spins": 0},
            {"balance": 8000, "cost_to_play": 200, "free_spins": 1, "final_balance": 8000, "final_free_spins": 0},
            {"balance": 10000, "cost_to_play": 100, "free_spins": 8, "final_balance": 10000, "final_free_spins": 7},
            {"balance": 0, "cost_to_play": 300, "free_spins": 0, "final_balance": 300, "final_free_spins": 0},
        ]

        for state in states:
            with self.subTest(state=state):
                pot = Pot(state['balance'], state['cost_to_play'])
                pot.free_spins = state['free_spins']
                pot.play()
                self.assertEqual(pot.balance, state["final_balance"])
                self.assertEqual(pot.free_spins, state["final_free_spins"])


    def test_payout(self):
        states = [
            {"balance": 10000, "cost_to_play": 100, "payout_amount": 5000, "cash": 5000, "free_spins_earned": 0},
            {"balance": 0, "cost_to_play": 100, "payout_amount": 500, "cash": 0, "free_spins_earned": 5},
            {"balance": 400, "cost_to_play": 50, "payout_amount": 500, "cash": 400, "free_spins_earned": 2},
            {"balance": 250, "cost_to_play": 200, "payout_amount": 600, "cash": 200, "free_spins_earned": 2},
        ]

        for state in states:
            with self.subTest(state=state):
                pot = Pot(state['balance'], state['cost_to_play'])
                payout = pot.payout(state['payout_amount'])
                self.assertEqual(payout.cash, state["cash"])
                self.assertEqual(payout.free_spins, state["free_spins_earned"])
            