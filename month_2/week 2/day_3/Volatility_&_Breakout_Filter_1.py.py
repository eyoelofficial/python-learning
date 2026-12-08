import numpy as np

opens  = np.array([100.0, 102.0, 101.0, 105.0, 104.0])
highs  = np.array([103.0, 103.0, 106.0, 106.0, 104.5])
lows   = np.array([99.0,  100.5, 100.0, 104.0, 103.0])
closes = np.array([99.5,  102.5, 105.0, 104.5, 103.5])
threshold = 4.0

def tag_bars(opens, closes):
    market = np.where(closes > opens, "bullish", "bearish")
    return market
market = tag_bars(opens, closes)
print(market)