import pandas as pd
from pathlib import Path

path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
df = pd.read_csv(path)

df["range"] = df["high"] - df["low"]
df["body"] = (df["close"] - df["open"]).abs()
df["pct_change"] = df["close"].pct_change()

#print(df[["close", "open", "range" ,"body","pct_change"]])

df["body_pct"]=df["body"]/df["range"].replace(0,float("nan"))
df["upper_wick"]=df["high"]-df[["open","close"]].max(axis=1)
df["lower_wick"]=df[["open","close"]].min(axis=1)-df["low"]

#print(df[["body_pct","pct_change","upper_wick","lower_wick"]])
threshold=df.loc[df["range"]>=0.50,["open", "close", "range", "body_pct", "upper_wick", "lower_wick"]].head(5)

print(threshold)
