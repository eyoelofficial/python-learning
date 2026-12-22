from pathlib import Path
import pandas as pd
from zoneinfo import ZoneInfo
import numpy as np

class DST_Catcher:
    def __init__(self) -> None:
        self.path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"

    def path_loader(self):
        if not self.path.exists(): raise FileNotFoundError("file not found")
        df = pd.read_csv(self.path)
        df["time"] = pd.to_datetime(df["time"], utc=True)
        return df.set_index("time").sort_index()

    def extract_session(self,df: pd.DataFrame, tz_name:str, data_slice:slice, start_hm: str, end_hm:str) -> tuple[pd.DataFrame, pd.DataFrame]:
        scoped = df.tz_convert(ZoneInfo(tz_name)).sort_index()
        if not scoped.index.is_monotonic_increasing:
            raise ValueError("index is not sorted")
        windowed = scoped.loc[data_slice]
        session = windowed.between_time(start_hm, end_hm, inclusive="both")
        session = session.tz_convert("UTC")
        return windowed, session

if __name__ == "__main__":
    output = DST_Catcher()
    df = output.path_loader()

    windowed, NY_session = output.extract_session(
            df,
            tz_name="America/New_York",
            data_slice=slice("2025-03-01", "2025-03-31"),
            start_hm="09:30",
            end_hm="16:00"
    )
    windowed, LD_session = output.extract_session(
            df,
            tz_name="Europe/London",
            data_slice=slice("2025-03-01", "2025-03-31"),
            start_hm="09:30",
            end_hm="16:00"
    )
    
    def calculations():
                overlap = len(NY_session.index.intersection(LD_session.index))
                num_ny_session = len(NY_session)
                num_ld_session = len(LD_session)
                ny_covered = np.divide(overlap, num_ny_session)*100
                ld_covered = np.divide(overlap, num_ld_session)*100
                return overlap, num_ny_session, num_ld_session, ny_covered, ld_covered
    overlap, num_ny_session, num_ld_session, ny_covered, ld_covered = calculations()
    
    print(f"num_ny_session: {num_ny_session} | num_ld_session: {num_ld_session}")
    print(f"overlap: {overlap}")
    print(f"ny_covered: {ny_covered}")
    print(f"ld_covered: {ld_covered}")