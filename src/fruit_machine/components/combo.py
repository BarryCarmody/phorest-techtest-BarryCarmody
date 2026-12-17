from abc import ABC, abstractmethod
from components.payout_method import PayoutMethod, PercentagePayout, SinglePlayMult

class Combo(ABC):
    """ Determine if slots matches a set combo"""
    @abstractmethod
    def evaluate(self, colours: tuple[str, ...]) -> bool:
        pass


class JackPot(Combo):
    def __init__(self):
        self.type = "Jackpot"
        self.reward = PercentagePayout(100)

    def evaluate(self, colours) -> bool:
        return len(set(colours)) == 1


class FullHouse(Combo):
    def __init__(self):
        self.type = "Full House"
        self.reward = PercentagePayout(50)

    
    def evaluate(self, colours) -> bool:
        return len(set(colours)) == len(colours)


class SmallPrize(Combo):
    def __init__(self, required_adjacent: int = 2):
        self.type = "Small Prize"
        self.reward = SinglePlayMult(5)
        self.required_adjacent = required_adjacent

    def evaluate(self, colours) -> bool:
        running = 1
        for i in range(1, len(colours)):
            if colours[i] == colours[i - 1]:
                running += 1
                if running == self.required_adjacent:
                    return True

            else:
                running = 1

        return False


class Miss(Combo):
    def __init__(self):
        self.type = "Miss"
        self.reward = SinglePlayMult(0)
    
    def evaluate(self, colours) -> bool:
        return True