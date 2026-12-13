import numpy as np

class coin_flip:
    def __init__(self):
        self.rng = np.random.default_rng(42)
        self.draw = self.rng.random(10)

    def win_rate(self):
        return np.where(self.draw < 0.50, 2,-1)

flip = coin_flip()

Draw = flip.win_rate()

print(type(Draw))
print(np.sum(Draw))