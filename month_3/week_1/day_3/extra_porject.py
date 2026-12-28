import matplotlib.pyplot as plt
import numpy as np
from contextlib import contextmanager
from pathlib import Path
import pandas as pd

class Load:
    def laod(self ,input_dir: Path) -> pd.DataFrame:
        if not input_dir.exists(): raise FileNotFoundError(f"File not found: {input_dir}")
        df = pd.read_csv(input_dir)
        if not "time" in df.columns: raise KeyError(f"requieded file is not found: 'time' ")
        df["time"]= pd.to_datetime(df["time"], utc=True)
        return df.set_index("time").sort_index()
    

@contextmanager
def managed_figure(out_path: str, figsize =(10,7), dpi=150):

    fig, axes = plt.subplots(2,1,figsize=figsize)
    try:
        yield fig, axes
        fig.tight_layout()
        fig.savefig(out_path, dpi=dpi)
    finally:
        plt.close(fig)
   
if __name__ == "__main__":

    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_dir = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
    ingest = Load()
    df = ingest.laod(input_dir)
    close = df["close"].dropna()
    prices = close.to_numpy(dtype=float)
    time = close.index
    returns = np.diff(prices)/ prices[:-1]
    sma20=df["close"].rolling(20).mean()
    with managed_figure("test2.png") as (fig, axes):
            axes[0].plot(time, prices, label="Close")
            axes[0].plot(time, sma20, label="sma-2")
            axes[0].set_title("nvda 1m clse & sma-20")
            axes[0].legend()
            axes[1].hist(returns, bins=4)
            
