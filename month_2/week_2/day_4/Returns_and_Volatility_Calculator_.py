import numpy as np

prices = np.array([100.0, 102.0, 101.0, 105.0, 103.0, 108.0])
initial_capital = 1000.0
window = 3

def return_and_volatility_calculator(prices, initial_capital, window):
    simple_returns = np.diff(prices) / prices[:-1] # is basically devideing the d/f to the inital to knwo how much chnage happned
    log_return = np.log(prices[1:])/prices[:-1] # simple returns cant clean up accros time.
    mean = np.mean(prices)
    overall_std = np.std(simple_returns)
    equity_curve = initial_capital * np.cumprod(1 + simple_returns)
    rolling_list =[]
    for i in range(len(simple_returns)-window+1):
        rolling_list.append(np.std(simple_returns[i: i+window]))
    rolling_std = np.array(rolling_list)
    return simple_returns, log_return, mean, overall_std, rolling_std, equity_curve

    
simple_returns, log_return, mean, overall_std, rolling_std, equity_curve = return_and_volatility_calculator(prices, initial_capital, window)

print(f"simple_returns: {simple_returns} | log_return: {log_return} | mean: {mean} | overall_std: {overall_std} | rolling_std: {rolling_std} | equity_curve: {equity_curve}")