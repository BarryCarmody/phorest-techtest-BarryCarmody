from components.payout import PayOut

class Pot:
    ''' Tracks the money in the machine to be won and free spins remaining'''
    def __init__(self, balance:int = 10000, cost_to_play:int = 100):
        self.balance = balance
        self.free_spins = 0
        self.cost_to_play = cost_to_play

    def play(self):
        if self.free_spins > 0:
            self.free_spins -= 1

        else:
            self.balance += self.cost_to_play

    def payout(self, payout_amount):
        shortfall = max(0, payout_amount - self.balance)
        earned_free_spins = -(-shortfall // self.cost_to_play)
        cash_payment = max(0, payout_amount - earned_free_spins * self.cost_to_play)

        self.balance -= cash_payment
        self.free_spins += earned_free_spins

        return PayOut(cash_payment, earned_free_spins)
