import numpy as np

bids = np.array([99.0, 198.0, 49.5])
ask = np.array([101.0, 202.0, 50.5])

def compute_price_metrics():
    spread = ask - bids
    mid=(ask+bids)/2
    spread_per= spread/mid*100

    print(f" spread: {spread} \n mid: {mid} \n spread_per: {spread_per}")


compute_price_metrics()
