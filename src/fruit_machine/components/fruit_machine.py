from components.slot import Slot

class FruitMachine:
    def __init__(self, slots:list[Slot]):
        self.slots = slots


    def spin(self) -> tuple[tuple[str], bool]:
        result = tuple(slot.spin() for slot in self.slots)

        # Check if Jackpot, To Be Made into separate class
        if len(set(result)) == 1:
            return result, True # Jackpot
        else:
            return result, False # Miss