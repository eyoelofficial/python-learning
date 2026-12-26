from loader import Load
from pathlib import Path
import pandas as pd
import numpy as np

class CorruptedMarketDataError(ValueError):
    def super__init__(*args):
        pass

    def audit_deduplicate_flag(self, df: pd.DataFrame):
        list_of_na = df[["open", "high", "low", "close", "volume"]].isna().any(axis=1)
        if  not len(df) == 0:
            pct_of_missing_data = np.divide(list_of_na.sum(), len(df))
            if pct_of_missing_data > 0.05: raise CorruptedMarketDataError(f"Missing data exceeds 5%: missing data in percentage {pct_of_missing_data*100}%")
        else:  raise CorruptedMarketDataError(f"Insufficent data: data found -> {len(df)}")
        cleaned_df = df.loc[~list_of_na].copy()
        dup_df = cleaned_df.index.duplicated(keep="last")
        dedup_df = cleaned_df.loc[~dup_df].copy()
        flaged = dedup_df.copy()
        flaged["is_zero_volume"] = dedup_df["volume"]  == 0
        return cleaned_df, dedup_df, flaged
    

        
if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_dir = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"

    ingest = Load()
    df = ingest.laod(input_dir)

    validate = CorruptedMarketDataError()
    cleaned_df, dedup_df, flaged = validate.audit_deduplicate_flag(df)

    print(len(df), len(cleaned_df), len(dedup_df), len(flaged))

    print(flaged.head(0))