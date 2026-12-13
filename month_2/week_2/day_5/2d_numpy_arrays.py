import numpy as np

sales = np.array([
    [10, 4],   # Day 0: 10 mugs, 4 notebooks
    [12, 5],   # Day 1: 12 mugs, 5 notebooks
    [9,  6],   # Day 2: 9 mugs,  6 notebooks
])

print("Shape:", sales.shape)               # (3, 2) -> 3 rows, 2 columns
print("Row 1, Col 0:", sales[1, 0])        # 12 (Day 1 mugs)
print("Col 1 (all days):", sales[:, 1])    # [4, 5, 6] (all notebook rows)

mean_per_item = np.mean(sales, axis=1)    # collapses rows -> [10.333..., 5.0] (2 values: mugs avg, notebooks avg)
total_per_day = np.sum(sales, axis=0)     # collapses cols -> [14, 17, 15] (3 values: Day 0, Day 1, Day 2 totals)

print( mean_per_item, total_per_day)