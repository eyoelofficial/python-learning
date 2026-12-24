from Alignment import load,combine
from pathlib import Path
import pandas as pd

def proffing(df: pd.DataFrame):
    rets = df.pct_change().dropna()
    vol = rets.groupby([rets.index.day_of_week, rets.index.hour])["AAPL"].std()
    aapl = vol.sort_values(ascending=False).head(5)
    return rets, vol, aapl

if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_NVDA = base_dir / "NVDA_Cleaned_market_data_.csv"
    input_AAPL =base_dir / "AAPL_Cleaned_market_data_.csv"

    df_A, df_N = load(input_AAPL,input_NVDA)
    df = combine(df_A, df_N)
    rets, vol, aapl = proffing(df)
        
    print(f" returns: {len(rets)} \n vol: {vol} \n aapl: {aapl}")
    
    