import random

class Slot:
    """ Individual slots that generate own colour"""
    def __init__(self, colours: list[str], rng: random.Random) -> None:
        self.colours = tuple(colours)
        self.rng = rng

    def spin(self) -> str:
        return self.rng.choice(self.colours)