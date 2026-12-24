import pandas as pd
from pathlib import Path
import numpy as np

class CorruptedMarketDataError(ValueError):
    
    def __init__(self, input_file: Path, output_file: Path) -> None:
        self.path = input_file

    def load(self) -> pd.DataFrame:
        if not self.path.exists():
            raise FileNotFoundError("required file not found")
        df = pd.read_parquet(self.path)
        if "time" in df.columns:
            df["time"] = pd.to_datetime(df["time"], utc=True)
            df = df.set_index("time")
        elif isinstance(df.index, pd.DatetimeIndex):
            if df.index.tz is None:
                df.index = df.index.tz_localize("UTC")
            else:
                df.index = df.index.tz_convert("UTC")
        else:
            raise CorruptedMarketDataError("Dataset must have a 'time' column or DatetimeIndex.")
        return df.sort_index()
        

    def audit_and_drop_na(self, df: pd.DataFrame):
        bad_na_mask = df[["open", "high", "low", "close", "volume"]].isna().any(axis=1)
        dropped_na = int(bad_na_mask.sum())
        if not len(df) == 0:
            missing_ratio = np.divide(dropped_na , len(df))
            if missing_ratio > 0.05: raise CorruptedMarketDataError(f"missing OHLCV ratio {missing_ratio} exceeds 5%")
        else:
            raise CorruptedMarketDataError(f"incficent data: {len(df)} data found")
        clean_df = df.loc[~bad_na_mask].copy()
        return clean_df, dropped_na, missing_ratio

    def deduplicate_timestamp(self, df: pd.DataFrame):
        dup_mask = df.index.duplicated(keep="last")
        dup_removed = int(dup_mask.sum())
        dedup_df = df.loc[~dup_mask].copy()
        return dup_mask, dup_removed, dedup_df

    def volume_flag(self, df: pd.DataFrame):
        flagged_df = df.copy()
        flagged_df["is_zero_volume"] = flagged_df["volume"].eq(0)
        zero_vol_bars = (np.sum(flagged_df["is_zero_volume"]))
        return flagged_df, zero_vol_bars

    def run(self, output_file: Path):
        raw_df = self.load()
        clean_df, dropped_na, missing_ratio = self.audit_and_drop_na(raw_df)
        dup_mask, dup_removed, dedup_df = self.deduplicate_timestamp(clean_df)
        flagged_df, zero_vol_bars = self.volume_flag(dedup_df)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        flagged_df.to_csv(output_file, index=True)
        return clean_df, dropped_na, missing_ratio, dup_mask,dup_removed,flagged_df,zero_vol_bars

if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data" 
    input_file = base_dir / "AAPL_us_stocks_1m_2025-01-01_2026-01-01.parquet"
    output_file = base_dir / "AAPL_Cleaned_market_data_.csv"


    cleaned = CorruptedMarketDataError(input_file, output_file)
    report= cleaned.run(output_file)

    raw_df = cleaned.load()
    clean_df, dropped_na, missing_ratio, dup_mask,dup_removed,flagged_df,zero_vol_bars = cleaned.run(output_file)

    print(f"len(raw_df): {len(raw_df)}, len(clean_df): {len(clean_df)}, dup_removed: {dup_removed}, dropped_na: {dropped_na}, zero_vol_bars: {zero_vol_bars}, report: {bool(report)} ")
