import numpy as np

class CumulativeSumCheck:
    def __init__(self) -> None:
        self.one_path = np.array([2.0, -1.0, -1.0, 2.0, 2.0])

    def cum_sum(self):
        return np.cumsum(self.one_path)

CumSumChe = CumulativeSumCheck()

x = CumSumChe.cum_sum()

print(x)