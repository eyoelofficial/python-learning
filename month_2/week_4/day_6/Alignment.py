from pathlib import Path
import pandas as pd

def load(input_AAPL: Path,input_NVDA: Path):
    if not input_AAPL.exists(): raise FileNotFoundError(f"File Not Found: {input_AAPL}")
    if not input_NVDA.exists(): raise FileNotFoundError(f"File Not Found: {input_NVDA}")
    df_A = pd.read_csv(input_AAPL)
    df_N = pd.read_csv(input_NVDA)
    if "time" in df_A.columns:
        df_A["time"] = pd.to_datetime(df_A["time"], utc=True)
    if "time" in df_N.columns:
        df_N["time"] = pd.to_datetime(df_N["time"], utc=True)
    return  df_A.set_index("time").sort_index(),df_N.set_index("time").sort_index()



def combine(df_A: pd.DataFrame, df_N: pd.DataFrame):
    df = pd.concat([df_A["close"],df_N["close"]], axis=1,join="inner")
    df.columns = ["AAPL", "NVDA"]
    return df


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_NVDA = base_dir / "NVDA_Cleaned_market_data_.csv"
    input_AAPL =base_dir / "AAPL_Cleaned_market_data_.csv"

    df_A, df_N = load(input_AAPL,input_NVDA)
    df = combine(df_A, df_N)

    print(f" shape: {df.shape} \n isna: {df.isna().sum()} \n head: {df.head(3)}")
    
    