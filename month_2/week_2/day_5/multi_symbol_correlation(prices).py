import numpy as np

# Columns: [XAUUSD, NAS100, US30, US500]
prices = np.array([
    [2600.0, 20000.0, 43000.0, 5800.0],
    [2626.0, 20200.0, 43430.0, 5858.0],
    [2600.0, 20100.0, 43200.0, 5820.0],
    [2652.0, 20400.0, 43600.0, 5900.0],
    [2678.0, 20600.0, 44000.0, 5950.0],
    [2660.0, 20800.0, 44400.0, 6010.0],
])

def multi_symbol_correlation(prices):
    returns = np.diff(prices, axis=0) / prices[:-1, :]
    shape = np.shape(returns)
    mean_returns = np.mean(returns, axis=0)
    corr_matrix = np.corrcoef(returns, rowvar=False)

    return returns, shape, mean_returns, corr_matrix

returns, shape, mean_returns, corr_matrix = multi_symbol_correlation(prices)

print(f"returns:\n {returns*100},\n shape: {shape},\n mean_returns: {mean_returns},\n corr_matrix:\n {corr_matrix}")