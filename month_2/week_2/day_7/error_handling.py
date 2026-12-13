def divide_ten(x):
    try:
        num = float(x)          # Step 1: risky conversion
        if num == 0:
            raise ValueError("Cannot be zero")
    except ValueError as e:
        print("Caught error:", e)   # Runs ONLY if try failed
    else:
        print("Result:", 10 / num)  # Runs ONLY if try succeeded
    finally:
        print("Done checking.\n")   # Runs ALWAYS

divide_ten("2")    # Runs try -> else -> finally
divide_ten("0")    # Runs try -> except -> finally
divide_ten("abc")  # Runs try -> except -> finally

import numpy as np

good = np.asarray([100, 105.5, 110], dtype=float)
# bad = np.asarray(["bad_tick", 105], dtype=float)

print(good, "\n")

arr = np.array([100.0, np.nan, np.inf, 50.0])

print(np.isfinite(arr))   # [ True False False  True]  -> True = clean
print(~np.isfinite(arr))  # [False  True  True False]  -> True = broken


arr = np.array([10.0, -5.0, 0.0, np.nan])

is_broken = ~np.isfinite(arr)   # [False, False, False,  True]
is_non_pos = (arr <= 0)         # [False,  True,  True, False]

bad_mask = is_broken | is_non_pos
print(bad_mask, "\n")  # [False  True  True  True] -> catches everything bad at once

arr = np.asarray([], dtype=float)

if arr.size == 0:
    raise ValueError("Array is empty! \n")
# Forces Python to stop and throw ValueError