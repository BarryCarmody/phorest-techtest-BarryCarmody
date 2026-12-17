from components.combo import Combo

class RewardEvaluator:
    """ Interprets colours spun and returns result """
    def __init__(self, combo_priorities: tuple[Combo]):
        self.combo_priorities = combo_priorities
    
    def determine_reward(self, colours: tuple[str, ...]) -> Combo:
        for combo in self.combo_priorities:
            if combo.evaluate(colours):
                return combo