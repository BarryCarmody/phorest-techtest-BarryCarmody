from dataclasses import dataclass

@dataclass(frozen=True)
class SpinResult:
    """ The outcome of one spin of the machine """
    colours: tuple[str, ...]
    is_jackpot: bool