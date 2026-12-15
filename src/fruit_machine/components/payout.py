from dataclasses import dataclass

@dataclass(frozen=True)
class PayOut:
    """ The outcome of one spin of the machine """
    cash: int
    free_spins: int