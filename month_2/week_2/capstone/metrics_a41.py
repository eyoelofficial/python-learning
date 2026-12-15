import numpy as np
from validation import SafeNumericalValidator

def metrics(cleaned_1, cleaned_2, initial_capital=10000.0):
    c1 = np.asarray(cleaned_1, dtype=float)
    c2 = np.asarray(cleaned_2, dtype=float)
    simple_ret = np.divide(c2-c1, c1, out=np.zeros_like(c1, float), where=c1>0,)
    valid = np.logical_and(c1 > 0, cleaned_2 > 0)
    ratio = np.divide(c2, c1, out=np.ones_like(c1, float), where=valid)
    log_ret = np.log(ratio)
    volatility = np.std(simple_ret, ddof=1)
    cum_growth = np.cumprod(1+simple_ret)
    equity = initial_capital * cum_growth
    peak = np.maximum.accumulate(equity)
    drawdown = np.divide(equity-peak, peak, out=np.zeros_like(equity, float), where=peak>0)
    max_drawdown = np.min(drawdown)
    return simple_ret, log_ret, volatility, cum_growth, equity, peak, drawdown,max_drawdown

if __name__ == "__main__":
    sample_1 = np.array([100.0, 0.0, 0.0, 50.0, 0.0])
    sample_2 = np.array([105.0, 50.0, 101.0, 0.0, 10.0])
    results = metrics(sample_1, sample_2, initial_capital=10000.0)
    print(f"metric: {results}")