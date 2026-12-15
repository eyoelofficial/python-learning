from pathlib import Path
import pandas as pd

path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"

def load_ohlcv(path: Path) -> pd.DataFrame:
    if not path.exists():raise FileNotFoundError(f"missing file: {path}")
    df = pd.read_csv(path)
    return df

df = load_ohlcv(path)

def inspect_ohlcv(df: pd.DataFrame):
    columns = df.columns
    head = df.head(2)
    describe = df.describe()
    return columns, head, describe

columns, head, describe = inspect_ohlcv(df)

print(f" \ncolumns: \n\n{columns} \nhead: \n{head} \n describe: {describe}")
df.info()