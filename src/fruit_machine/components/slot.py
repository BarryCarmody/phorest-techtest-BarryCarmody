import random

class Slot:
    def __init__(self, colours: list[str], rng: random.Random) -> None:
        self.colours = tuple(colours)
        self.randomiser = rng

    def spin(self) -> str:
        return self.randomiser.choice(self.colours)