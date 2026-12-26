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

if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_dir = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
    ingest = Load()
    df = ingest.laod(input_dir)

    print(df.head(0))