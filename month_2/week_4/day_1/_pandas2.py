from pathlib import Path
import pandas as pd

cvs_path = Path.home() / "OneDrive" / "Desktop" / "tick_data" / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"

df = pd.read_csv(cvs_path)

columns = df.columns
head = df.head(2)

print(f" \ncolumns: \n\n{columns} \nhead: \n{head}  \ninfo:\n ")
df.info()