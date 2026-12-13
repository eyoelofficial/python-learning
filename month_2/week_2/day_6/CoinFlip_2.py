import numpy as np

class CoinFlip_WinRate_Simulator:
    def __init__(self) -> None:
        self.rng = np.random.default_rng(0)
        self.draw = self.rng.random((1000,100))

    def simulate(self):
        persenatges = [0.40, 0.50, 0.60]
        self.data =[]
        for x in persenatges:
            self.returns = np.where(self.draw < (x) ,2,-1)
            (self.data.append(self.returns))
        return self.data
    
    def outcome(self):
        self.out = []
        for data in self.data:
            self.cum_ = np.cumsum(data, 1)
            self.out.append(self.cum_)
        return self.out

answer = CoinFlip_WinRate_Simulator()

answer.simulate()
cumsum = answer.outcome()

def output(cumsum):
    cumsum = np.asarray(cumsum)
    mean_i = []
    above_zero_i = []
    min_i = []
    max_i = []

    for i in range(len(cumsum)):
        mean = np.mean (cumsum[i,:, -1])
        mean_i.append(mean)
        above_zero = np.mean (cumsum[i,:, -1]>0)
        above_zero_i.append(above_zero)
        min_ = np.min(cumsum[i,:, -1])
        min_i.append(min_)
        max_ = np.max(cumsum[i,:, -1])
        max_i.append(max_)
        shape = np.shape(cumsum)

        

    return(mean_i, max_i, min_i,shape,above_zero_i, cumsum)

mean_i, max_i, min_i,shape,above_zero_i, cumsum = output(cumsum)

print(f" mean: {mean_i}\n min: {min_i}\n max: {max_i}\n shape: {shape},\n above zero: {above_zero_i}")