from pathlib import Path
import pandas as pd

class Load:
    def __init__(self) -> None:
        pass
    def laod(self ,input_dir: Path) -> pd.DataFrame:
        if not input_dir.exists(): raise FileNotFoundError(f"File not found: {input_dir}")
        else:
            df = pd.read_csv(input_dir)
        if not "time" in df.columns: raise KeyError(f"requieded file is not found: 'time' ")
        else:
            df["time"]= pd.to_datetime(df["time"], utc=True)
        return df.set_index("time").sort_index()

   
def daily_resampling(df: pd.DataFrame, close: pd.Series ):
    daily_returns = close.resample("1D").last().dropna().pct_change().dropna()
    mean = daily_returns.mean()
    std = daily_returns.std()
    skewness = daily_returns.skew()
    kurtosis = daily_returns.kurt()
    return daily_returns,mean,std,skewness,kurtosis

if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_dir = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
    ingest = Load()
    df = ingest.laod(input_dir)
    close = df["close"].dropna()
    daily_returns,mean,std,skewness,kurtosis = daily_resampling(df, close)


    print(daily_returns.head(5).__round__(2)*100,mean.__round__(2), std.__round__(2), skewness.__round__(2), kurtosis.__round__(2))