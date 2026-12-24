from Alignment import load,combine
from profing import proffing
from pathlib import Path
import pandas as pd
from collections import namedtuple, defaultdict, Counter

sessionVol = namedtuple("sessionVol", ["symbol", "weekday", "hour", "vol", "count"])

def session_name(hour: int) -> str:
    if 0 <= hour <= 7:return "ASIA"
    elif 8 <= hour <= 12:return "LONDON"
    elif 13 <= hour <= 20:return "NY"
    else: return "OFF"

def summerize(vol_series, symbol, counts_series):
    bucket = defaultdict(list)
    counts = Counter()
    for (day, hr), val in vol_series.items():
        obs = (counts_series.loc[(day, hr)])
        recoreds = (sessionVol(symbol, day, hr, val, obs))
        bucket[symbol].append(recoreds)
        counts[session_name(hr)] += 1
    return bucket, counts


if __name__ == "__main__":
    base_dir = Path.home() / "OneDrive" / "Desktop" / "tick_data"
    input_NVDA = base_dir / "NVDA_Cleaned_market_data_.csv"
    input_AAPL =base_dir / "AAPL_Cleaned_market_data_.csv"

    df_A, df_N = load(input_AAPL,input_NVDA)
    df = combine(df_A, df_N)
    rets, vol, aapl = proffing(df)

    counts_series = rets.groupby([rets.index.day_of_week, rets.index.hour])["AAPL"].count()

    buckets, counts = summerize(aapl, "AAPL", counts_series)

    print(counts)
    print(buckets["AAPL"][0])



        
    #print(f" returns: {len(rets)} \n vol: {vol} \n aapl: {aapl}")
    