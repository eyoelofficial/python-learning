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
