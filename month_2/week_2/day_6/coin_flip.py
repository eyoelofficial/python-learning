import numpy as np



class TradeSetup:

    def __init__(self):
        self.rng = np.random.default_rng(101)
        self.uniform = self.rng.uniform(-1.0,1.0,size=10000)
        self.normal = self.rng.normal(loc=0, scale=1.0, size=10000)

    def check_uniform(self):
        return (
        np.min(self.uniform),
        np.max(self.uniform),
        np.mean(self.uniform),
        np.std(self.uniform)
        )
    

    def check_normal(self):
        return (
        np.min(self.normal),
        np.max(self.normal),
        np.mean(self.normal),
        np.std(self.normal)
        )

setup = TradeSetup()

min_unif, max_unif, mean_unif, std_unif = setup.check_uniform()
min_norm, max_norm, mean_norm, std_norm = setup.check_normal()

print(f" min unif: {min_unif} | min norm {min_norm} ")
print(f" max unif: {max_unif} | max norm {max_norm} ")
print(f" mean unif: {mean_unif} | mean norm {mean_norm} ")
print(f" std unif: {std_unif} | std norm {std_norm} ")
