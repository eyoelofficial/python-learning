import pandas as pd
from pathlib import Path

path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
df = pd.read_csv(path)

df["range"] = df["high"] - df["low"]
df["body"] = (df["close"] - df["open"]).abs()
df["pct_change"] = df["close"].pct_change()

print(df[["close", "open", "range" ,"body","pct_change"]])

