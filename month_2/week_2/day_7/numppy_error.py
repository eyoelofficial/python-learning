import numpy as np

prev_p = np.array([100.0, 0.0, 50.0, 100.0, 0.0])
curr_p = np.array([105.0, 50.0, 55.0, 90.0, 10.0])

raw_ret = (curr_p - prev_p) / prev_p
safe_ret = np.where(prev_p > 0, (curr_p - prev_p) / prev_p, 0.0)
safe_ret = np.divide(curr_p - prev_p, prev_p, out=np.zeros_like(prev_p, dtype=float), where=prev_p > 0,)

print("raw_ret: ", raw_ret)
print("safe_ret:", safe_ret)
