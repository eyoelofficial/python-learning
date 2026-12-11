import numpy as np

sales = np.array([
    [10, 4],   # Day 0
    [12, 5],   # Day 1
    [9,  6],   # Day 2
])                                     # shape: (3, 2)

item_avg = np.mean(sales, axis=0)      # [10.33, 5.0] -> shape: (2,)

# Broadcasting stretches (2,) across all 3 rows of (3, 2) automatically:
diff_from_avg = sales - item_avg       # shape: (3, 2)

print("item avg",item_avg)
print("diff form item ",diff_from_avg)