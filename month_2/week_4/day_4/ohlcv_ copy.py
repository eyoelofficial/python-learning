from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd


class CorruptedMarketDataError(ValueError):
    """Raised when OHLCV data fails structural or missing-data thresholds."""


@dataclass(frozen=True)
class CleaningReport:
    rows_in: int
    dropped_na: int
    missing_ratio: float
    dups_removed: int
    zero_vol_bars: int
    rows_out: int
    output_path: Path


class MarketDataCleaner:
    REQUIRED_COLS = ("open", "high", "low", "close", "volume")

    def __init__(self, input_path: Path, max_missing_ratio: float = 0.05) -> None:
        self.input_path = input_path
        self.max_missing_ratio = max_missing_ratio

    def load(self) -> pd.DataFrame:
        if not self.input_path.exists():
            raise FileNotFoundError(f"Required file not found: {self.input_path}")

        df = pd.read_parquet(self.input_path)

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

        missing_cols = [col for col in self.REQUIRED_COLS if col not in df.columns]
        if missing_cols:
            raise CorruptedMarketDataError(f"Missing required OHLCV columns: {missing_cols}")

        return df.sort_index()

    def audit_and_drop_na(self, df: pd.DataFrame) -> tuple[pd.DataFrame, int, float]:
        if df.empty:
            raise CorruptedMarketDataError("Insufficient data: 0 rows found.")

        bad_na_mask = df[list(self.REQUIRED_COLS)].isna().any(axis=1)
        dropped_na = int(bad_na_mask.sum())
        missing_ratio = float(dropped_na / len(df))

        if missing_ratio > self.max_missing_ratio:
            raise CorruptedMarketDataError(
                f"Missing OHLCV ratio {missing_ratio:.2%} exceeds {self.max_missing_ratio:.0%} limit."
            )

        clean_df = df.loc[~bad_na_mask].copy()
        return clean_df, dropped_na, missing_ratio

    def deduplicate_timestamps(self, df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
        dup_mask = df.index.duplicated(keep="last")
        dups_removed = int(dup_mask.sum())
        dedup_df = df.loc[~dup_mask].copy()
        return dedup_df, dups_removed

    def flag_zero_volume(self, df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
        flagged_df = df.copy()
        flagged_df["is_zero_volume"] = flagged_df["volume"].eq(0)
        zero_vol_bars = int(flagged_df["is_zero_volume"].sum())
        return flagged_df, zero_vol_bars

    def run(self, output_path: Path) -> CleaningReport:
        raw_df = self.load()
        rows_in = len(raw_df)

        df, dropped_na, missing_ratio = self.audit_and_drop_na(raw_df)
        df, dups_removed = self.deduplicate_timestamps(df)
        df, zero_vol_bars = self.flag_zero_volume(df)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=True)

        return CleaningReport(
            rows_in=rows_in,
            dropped_na=dropped_na,
            missing_ratio=missing_ratio,
            dups_removed=dups_removed,
            zero_vol_bars=zero_vol_bars,
            rows_out=len(df),
            output_path=output_path,
        )


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_file = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.parquet"
    output_file = base_dir / "clean_market_data.csv"

    cleaner = MarketDataCleaner(input_path=input_file, max_missing_ratio=0.05)
    report = cleaner.run(output_path=output_file)

    print(
        f"rows_in={report.rows_in} | rows_out={report.rows_out} | "
        f"dropped_na={report.dropped_na} ({report.missing_ratio:.2%}) | "
        f"dups_removed={report.dups_removed} | zero_vol_bars={report.zero_vol_bars} | "
        f"saved={report.output_path}"
    )