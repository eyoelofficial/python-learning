from pathlib import Path
import pandas as pd
from zoneinfo import ZoneInfo

path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"

def data_loader(path: Path) -> pd.DataFrame:
    if not path.exists(): raise FileNotFoundError("file not found.")
    df = pd.read_csv(path)
    df["time"] = pd.to_datetime(df["time"], utc=True)
    return df.set_index("time").sort_index()
    
df = data_loader(path)

def extract_session(df: pd.DataFrame, tz_name:str, data_slice:slice, start_hm: str, end_hm:str) -> tuple[pd.DataFrame, pd.DataFrame]:
    scoped = df.tz_convert(ZoneInfo(tz_name)).sort_index()
    if not scoped.index.is_monotonic_increasing:
        raise ValueError("index is not sorted")
    windowed = scoped.loc[data_slice]
    session = windowed.between_time(start_hm, end_hm, inclusive="both")
    return windowed, session


if __name__ == "__main__":
    df = data_loader(path)
    windowed, session = extract_session(
        df,
        tz_name="America/New_York",
        data_slice=slice("2025-03-01", "2025-03-31"),
        start_hm="09:30",
        end_hm="16:00"
        )
    print(len(windowed), "|" , len(session))