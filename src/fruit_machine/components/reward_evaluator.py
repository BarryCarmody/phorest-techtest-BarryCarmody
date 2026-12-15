class RewardEvaluator:
    """ Interprets colours spun and returns result """
    def is_jackpot(self, colours: tuple[str, ...]) -> bool:
        return len(set(colours)) == 1