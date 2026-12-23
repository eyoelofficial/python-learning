from resampling import load
from pathlib import Path
import pandas as pd


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_file_dir = base_dir / "Cleaned_market_data_.csv"

    df = load(input_file_dir)

    agg_rules = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    df_1H = df.resample("1h").agg(agg_rules).dropna(subset=["open","high","low","close"])
    df_4H = df.resample("4h").agg(agg_rules).dropna(subset=["open","high","low","close"])

    df_1H["ema_20_1h"] = df_1H["close"].ewm(span=20, adjust=False).mean()
    prev_close = df_1H["close"].shift(1)
    tr = pd.concat([df_1H["high"] - df_1H["low"], (df_1H["high"] - prev_close).abs(), (df_1H["low"] - prev_close).abs()], axis=1).max(axis=1)
    df_1H["atr_1h"] = tr.rolling(14).mean()

    print(df_1H[["close","ema_20_1h","atr_1h"]].tail(5), "\n", df_1H[["ema_20_1h","atr_1h"]].isna().sum())
