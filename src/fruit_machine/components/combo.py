from abc import ABC, abstractmethod
from components.payout_method import PayoutMethod, PercentagePayout, SinglePlayMult

class Combo(ABC):
    """ Determine if slots matches a set combo"""
    @abstractmethod
    def evaluate(self, colours: tuple[str, ...]):
        pass


class JackPot(Combo):
    def __init__(self):
        self.type = "Jackpot"
        self.reward = PercentagePayout(100)

    def evaluate(self, colours):
        return len(set(colours)) == 1


class FullHouse(Combo):
    def __init__(self):
        self.type = "Full House"
        self.reward = PercentagePayout(50)

    
    def evaluate(self, colours):
        return len(set(colours)) == len(colours)


class SmallPrize(Combo):
    def __init__(self):
        self.type = "Small Prize"
        self.reward = SinglePlayMult(5)

    def evaluate(self, colours):
        for i in range(1, len(colours)):
            if colours[i] == colours[i - 1]:
                return True

        return False


class Miss(Combo):
    def __init__(self):
        self.type = "Miss"
        self.reward = SinglePlayMult(0)
    
    def evaluate(self, colours):
        return True