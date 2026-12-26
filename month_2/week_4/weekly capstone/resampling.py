from loader import Load
from validation import CorruptedMarketDataError
from pathlib import Path
import pandas as pd

class DataFrame_map:

    def __init__(self):
        pass

    def resampling(self, df: pd.DataFrame):
        agg_rules = {"open": "first", "high": "max", "close": "last", "low": "min", "volume": "sum"}
        df_5m = df.resample("5min", closed="left", label="left").agg(agg_rules).dropna(subset=["open", "high", "low", "close" ])
        df_15m = df.resample("15min", closed="left", label="left").agg(agg_rules).dropna(subset=["open", "high", "low", "close" ])
        df_1h = df.resample("1h", closed="left", label="left").agg(agg_rules).dropna(subset=["open", "high", "low", "close" ])
        return df_5m, df_15m, df_1h


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_dir = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"

    ingest = Load()
    df = ingest.laod(input_dir)

    validate = CorruptedMarketDataError()
    cleaned_df, dedup_df, flaged = validate.audit_deduplicate_flag(df)
    df = flaged.copy()

    resam = DataFrame_map()
    df_5m, df_15m, df_1h = resam.resampling(df)

    print(len(df_5m), len(df_15m), len(df_1h))