import pandas as pd
import numpy as np
from pathlib import Path

path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
df = pd.read_csv(path)

slicing_loc = df.loc[0:4, ["high","low"]]
#print(slicing_loc)

high_vol = np.where(df["volume"] > 100, "buy", "sell")

#print(high_vol)

filtered = df.loc[df["volume"] > 100000, ["open","close","volume"]]

#print(filtered)

filtered_2 = df.loc[df["close"]>df["open"],["open","close"]]
#print(filtered_2)