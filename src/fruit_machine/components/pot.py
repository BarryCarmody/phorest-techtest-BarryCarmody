import logging
from components.payout import PayOut

logger = logging.getLogger(__name__)
class Pot:
    ''' Tracks the money in the machine to be won and free spins remaining'''
    def __init__(self, balance:int = 10000, cost_to_play:int = 100):
        self.balance = balance
        self.free_spins = 0
        self.cost_to_play = cost_to_play

    def play(self) -> None:
        if self.free_spins > 0:
            self.free_spins -= 1
            logger.info("paid with free spin, balance= %d free_spins= %d", self.balance, self.free_spins)
        else:
            self.balance += self.cost_to_play
            logger.info("paid with cash, balance= %d free_spins= %d", self.balance, self.free_spins)

    def payout(self, payout_amount)->PayOut:
        shortfall = max(0, payout_amount - self.balance)
        earned_free_spins = -(-shortfall // self.cost_to_play)
        cash_payment = max(0, payout_amount - earned_free_spins * self.cost_to_play)

        self.balance -= cash_payment
        self.free_spins += earned_free_spins
        logger.info("payout_amount= %d cash_payment= %d, earned_free_spins= %d, balance= %d", payout_amount, cash_payment, earned_free_spins, self.balance)
        if self.free_spins:
            logger.warning("pot short by %d, awarded %d free spins", shortfall, earned_free_spins)
        return PayOut(cash_payment, earned_free_spins)
