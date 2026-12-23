from pathlib import Path
import pandas as pd

def load(input_file_dir: Path) -> pd.DataFrame:
    if not input_file_dir.exists(): raise FileNotFoundError(f"file not found: {input_file_dir}")
    df = pd.read_csv(input_file_dir)
    if "time" in df.columns:
        df["time"] = pd.to_datetime(df["time"], utc=True)
        df = df.set_index("time")
    return df.sort_index()


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_file_dir = base_dir / "Cleaned_market_data_.csv"

    df = load(input_file_dir)

    agg_rules = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    df_1H = df.resample("1h").agg(agg_rules).dropna(subset=["open","high","low","close"])
    df_4H = df.resample("4h").agg(agg_rules).dropna(subset=["open","high","low","close"])


    print(f"df_1M: {len(df)} ,df_1H: {len(df_1H)}, df_4H: {len(df_4H)}")
   
    df_1H["sma_20_1h"] = df_1H["close"].rolling(20).mean()
    df_1H["ret_1h"] = df_1H["close"].pct_change()
    df_1H["vol_20_1h"] = df_1H["ret_1h"].rolling(20).std()

    print(df_1H[["close","sma_20_1h","ret_1h","vol_20_1h"]].tail(5), "\n", df_1H[["sma_20_1h", "ret_1h", "vol_20_1h"]].isna().sum())

    df_1H["ema_20_1h"] = df_1H["close"].ewm(span=20, adjust=False).mean()
    prev_close = df_1H["close"].shift(1)
    tr = pd.concat([df_1H["high"] - df_1H["low"], (df_1H["high"] - prev_close).abs(), (df_1H["low"] - prev_close).abs()], axis=1).max(axis=1)
    df_1H["atr_1h"] = tr.rolling(14).mean()

    print(df_1H[["close","ema_20_1h","atr_1h"]].tail(5), "\n", df_1H[["ema_20_1h","atr_1h"]].isna().sum())