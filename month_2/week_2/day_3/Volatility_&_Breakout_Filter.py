import numpy as np

opens  = np.array([100.0, 102.0, 101.0, 105.0, 104.0])
highs  = np.array([103.0, 103.0, 106.0, 106.0, 104.5])
lows   = np.array([99.0,  100.5, 100.0, 104.0, 103.0])
closes = np.array([99.5,  102.5, 105.0, 104.5, 103.5])
threshold = 4.0

def Volatility_and_Breakout_Filter(opens,highs,lows,closes,threshold):
    daily_range=highs-lows
    volatility = daily_range > threshold
    bullish = closes > opens
    filtered = ((volatility) | (bullish))

    return volatility, bullish, filtered

volatility, bullish, filtered = Volatility_and_Breakout_Filter(opens,highs,lows,closes,threshold)

print(f"volatility: {volatility}, bullsih: {bullish}")
print(f"filtered: {filtered}")