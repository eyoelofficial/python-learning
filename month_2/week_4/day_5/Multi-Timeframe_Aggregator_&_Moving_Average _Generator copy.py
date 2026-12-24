from pathlib import Path
import pandas as pd

def load(input_file_dir: Path) -> pd.DataFrame:
    if not input_file_dir.exists(): raise FileNotFoundError(f"file not found: {input_file_dir}")
    df = pd.read_csv(input_file_dir)
    if "time" in df.columns:
        df["time"] = pd.to_datetime(df["time"], utc=True)
        df = df.set_index("time")
    return df.sort_index()

def resample(df: pd.DataFrame, tf: str):
        TIMEFRAME = {"1H": "1h", "4H": "4h", "1D": "1D"}
        AGG_RULES = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
        if tf not in TIMEFRAME: raise ValueError(f"Unsupported timeframe: {tf}")
        try:
            rule = TIMEFRAME[tf]
            return df.resample(rule).agg(AGG_RULES).dropna(subset=["open","high","low","close"])
        except: raise ValueError(f"Unsupported timeframe: {tf}")
             
            

if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_file_dir = base_dir / "Cleaned_market_data_.csv"

    df = load(input_file_dir)
    tfs = ("1H", "4H", "1D", "99h")
    for tf in tfs:
        df_ = resample(df, tf)
        print(f"{tf}: {len(df_)}")
