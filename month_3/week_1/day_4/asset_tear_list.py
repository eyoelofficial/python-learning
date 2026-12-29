from asset_tear_sheet import Load, daily_resampling
from pathlib import Path
import pandas as pd
import numpy as np

def tail_risk(daily_returns: pd.Series):
    bperfrom = daily_returns.max()
    bday = daily_returns.idxmax()
    wperfrom = daily_returns.min()
    wday = daily_returns.idxmin()
    var = np.percentile(daily_returns, 5)
    cvar =np.mean( daily_returns[daily_returns <= var])
    return bperfrom, bday, wperfrom, wday, var, cvar

def rolling_sharpe(daily_returns: pd.Series, window: int = 20, periods_per_year: int = 252):
    r = daily_returns.rolling(window) 
    sharpe = (r.mean() / r.std()) * np.sqrt(periods_per_year)
    return r, sharpe



if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_dir = base_dir / "NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv"
    ingest = Load()
    df = ingest.laod(input_dir)
    close = df["close"].dropna()
    daily_returns,mean,std,skewness,kurtosis = daily_resampling(df, close)

    bperfrom, bday, wperfrom, wday, var, cvar = tail_risk(daily_returns)
    window: int =60
    periods_per_year: int =252
    r, sharpe = rolling_sharpe(daily_returns, window, periods_per_year)
    #print(f"bperfrom: {bperfrom:.2}, bday: {bday:.2}, wday: {wday:.2}, wperfrom: {wperfrom:.2}, var: {var:.2}, cvar: {cvar:.2}, ")
    print(f"{sharpe.dropna().iloc[-1]:.2}")