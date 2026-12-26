from loader import Load
from validation import CorruptedMarketDataError
from resampling import DataFrame_map
from pathlib import Path
import pandas as pd
import numpy as np

class Indicators:
    def __int__(self):
        pass

    def indicator(self, df_1h: pd.DataFrame, w: int, a: int):
        if not df_1h.index.is_unique:
            raise ValueError("Index contains duplicate timestamps")
        if not df_1h.index.is_monotonic_increasing:
            raise ValueError("Index must be sorted ascending")
        df_1h["log_ret"] = np.log(np.divide(df_1h["close"],df_1h["close"].shift(1)))
        df_1h["spl_ret"] =df_1h["close"].pct_change()
        df_1h["rolling"] =  df_1h["log_ret"].rolling(window=w, min_periods=w).std(ddof=1)
        df_1h["sma_1h"] = df_1h["close"].rolling(window=w, min_periods=w).mean()
        df_1h["ema_1h"] = df_1h["close"].ewm(span=w, adjust=False, min_periods=w).mean()
        prev_close = df_1h["close"].shift(1)
        tr = pd.concat([df_1h["high"] - df_1h["low"], (df_1h["high"] - prev_close).abs(), (df_1h["low"] - prev_close).abs()], axis=1).max(axis=1)
        df_1h["atr_1h"] = tr.rolling(a, min_periods=a).mean()
        return df_1h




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

    w=20
    a=14
    ind = Indicators()
    df = ind.indicator(df_1h,w,a)

    print(df_1h[["log_ret", "spl_ret", "rolling", "sma_1h", "ema_1h", "atr_1h"]].notna().sum())