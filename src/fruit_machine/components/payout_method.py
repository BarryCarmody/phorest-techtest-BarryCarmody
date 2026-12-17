from abc import ABC, abstractmethod

class PayoutMethod(ABC):
    ''' Calculate the payout for a given result '''
    @abstractmethod
    def calculate(self, pot = 10000, cost_to_play = 100) -> int:
        pass


class PercentagePayout(PayoutMethod):
    def __init__(self, percentage: int):
        self.percentage = percentage

    def calculate(self, pot = 10000, cost_to_play = 100) -> int:
        return (pot * self.percentage) // 100


class SinglePlayMult(PayoutMethod):
    def __init__(self, mult: int):
        self.mult = mult

    def calculate(self, pot = 10000, cost_to_play = 100) -> int:
        return cost_to_play * self.mult
