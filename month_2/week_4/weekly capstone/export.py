from loader import Load
from validation import CorruptedMarketDataError
from resampling import DataFrame_map
from indicators import Indicators
from align import combine
from pathlib import Path
import pandas as pd

def export(df_output: pd.DataFrame, output_dir: Path):
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    df_output.to_csv(output_dir, index=True)


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    nvda_dir = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
    appl_dir = base_dir / "AAPL_us_stocks_1m_2025-01-01_2026-01-01.csv"
    output_dir = base_dir/ "exported data.csv"

    ingest = Load()
    df_nvda = ingest.laod(nvda_dir)
    df_appl = ingest.laod(appl_dir)

    validate = CorruptedMarketDataError()
    cleaned_df_nvda, dedup_df_nvda, flaged_nvda = validate.audit_deduplicate_flag(df_nvda)
    df_nvda = flaged_nvda.copy()
    cleaned_df_appl, dedup_df_appl, flaged_appl = validate.audit_deduplicate_flag(df_appl)
    df_appl = flaged_appl.copy()

    resam = DataFrame_map()
    df_5m_nvda, df_15m_nvda, df_1h_nvda = resam.resampling(df_nvda)
    df_5m_appl, df_15m_appl, df_1h_appl = resam.resampling(df_appl)

    w=20
    a=14
    ind = Indicators()
    df_nvda = ind.indicator(df_1h_nvda,w,a)
    df_appl = ind.indicator(df_1h_appl,w,a)

    df_output = combine(df_nvda, df_appl)

    if export(df_output, output_dir):
        print("worked")
