from pathlib import Path
import pandas as pd

path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"

def data_loader(path: Path) -> pd.DataFrame:
    if not path.exists(): raise FileNotFoundError("file not found.")
    df = pd.read_csv(path)
    return df
df = data_loader(path)

def Candle_Anatomy_Analyzer(df: pd.DataFrame):
    df["range"] = df["high"] - df["low"]
    df["body"] = (df["close"] - df["open"]).abs()
    df["pct_change"] = df["close"].pct_change()
    df["body_pct"] = df["body"]/df["range"].replace(0,float("NaN"))
    df["upper_wick"] = df["high"] - df[["open","close"]].max(axis=1)
    df["lower_wick"] = df[["open","close"]].min(axis=1) - df["low"]
    high_range = df.loc[df["range"] >= 0.50,  ["open", "close", "range", "body", "body_pct"]].head(5)
    return df, high_range
        

df,high_range = Candle_Anatomy_Analyzer(df)
print(df[["open", "high", "low", "close", "range", "body", "body_pct", "upper_wick", "lower_wick"]].head(5))
print(high_range)