import numpy as np

def clean_price(raw):
    try:
        price = np.asarray(raw, dtype=float)
        if np.size(raw) == 0:
            raise ValueError("empty input")
    except ValueError as e:
        print(f"bad input: {e}")
    else:
        bad = ~np.isfinite(price) | (price <= 0)
        cleaned = np.where(bad ,0, price)
        print(f"price is cleaned. \n {cleaned}")
        return cleaned
    finally:
        print("check finished \n")

clean_arr = [1,2,3,4]
dirty_arr =[100.0, np.nan, 0.0, -4.0, np.inf, 105.0]
bad_arr = ["abc", 100.0]
empty_arr = []

cleaned = clean_price(clean_arr)
cleaned = clean_price(dirty_arr)
cleaned = clean_price(bad_arr)
cleaned = clean_price(empty_arr)

print(cleaned)