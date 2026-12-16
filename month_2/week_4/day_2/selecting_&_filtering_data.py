import pandas as pd
from pathlib import Path

path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
df = pd.read_csv(path)

columns = df.columns

slicing_iloc = df.iloc[0:3, 4]
slicing_loc = df.loc[0:3, "close"]

print(columns)
print(slicing_iloc, "\n",slicing_loc)
