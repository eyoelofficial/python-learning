import matplotlib.pyplot as plt
import numpy as np
from contextlib import contextmanager

@contextmanager
def managed_figure(out_path: str, figsize =(10,7), dpi=150):

    fig, axes = plt.subplots(2,1,figsize=figsize)
    try:
        yield fig, axes
        fig.tight_layout()
        fig.savefig(out_path, dpi=dpi)
    finally:
        plt.close(fig)
   
if __name__ == "__main__":
    day = np.array([1,2,3,4,5])
    prices = np.array([100,102, 101, 105, 108])
    x = np.diff(prices)/ prices[:-1]
    sma2= (prices[:-1]+prices[1:])/2
    with managed_figure("test2.png") as (fig, axes):
        axes[0].plot(day, prices, label="Close")
        axes[0].plot(day[1:], sma2, label="sma-2")
        axes[0].legend()
        axes[1].hist(x, bins=4)
    
