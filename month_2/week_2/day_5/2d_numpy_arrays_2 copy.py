import numpy as np

# Shape: (4 days, 3 variables)
data = np.array([[0,  120, 5],
                 [12.0, 40,  45],
                 [2.0,  110, 8],
                 [15.0, 30,  52]])

# rowvar=False because variables are in COLUMNS
corr = np.corrcoef(data, rowvar=False)
print("Shape:", corr.shape)   # (3, 3) -> 3 variables x 3 variables
print(corr)
print(np.round(corr, 2))
# [[ 1.   -0.99  0.99]   <- Rain vs Rain (1.0), Rain vs Ice Cream (-0.99), Rain vs Umbrellas (+0.99)
#  [-0.99  1.   -1.  ]
#  [ 0.99 -1.    1.  ]]