from dataclasses import dataclass
from components.combo import Combo
from components.payout import PayOut

@dataclass(frozen=True)
class SpinResult:
    """ The outcome of one spin of the machine """
    colours: tuple[str, ...]
    combo: Combo
    reward: PayOut