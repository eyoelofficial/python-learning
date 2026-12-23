from resampling import load
from pathlib import Path


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_file_dir = base_dir / "Cleaned_market_data_.csv"

    df = load(input_file_dir)

    agg_rules = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    df_1H = df.resample("1h").agg(agg_rules).dropna(subset=["open","high","low","close"])
    df_4H = df.resample("4h").agg(agg_rules).dropna(subset=["open","high","low","close"])

    df_1H["sma_20_1h"] = df_1H["close"].rolling(20).mean()
    df_1H["ret_1h"] = df_1H["close"].pct_change()
    df_1H["vol_20_1h"] = df_1H["ret_1h"].rolling(20).std()

    print(df_1H[["close","sma_20_1h","ret_1h","vol_20_1h"]].tail(5), "\n", df_1H[["sma_20_1h", "ret_1h", "vol_20_1h"]].isna().sum())
    