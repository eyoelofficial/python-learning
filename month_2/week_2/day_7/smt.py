import numpy as np


def clean_lot_sizes(raw_lots):
    lots = None
    try:
        # 1. Try converting raw input into a float NumPy array
        lots = np.asarray(raw_lots, dtype=float)
        if lots.size == 0:
            raise ValueError("Lot array cannot be empty.")
    except (TypeError, ValueError) as err:
        # 2. Runs ONLY if conversion failed or array was empty
        print(f"[ERROR] Invalid input: {err}")
        return np.array([], dtype=float)
    else:
        # 3. Runs ONLY if try succeeded with zero errors
        bad_mask = ~np.isfinite(lots) | (lots <= 0)
        print(f"[INFO] Found {np.sum(bad_mask)} bad entries (NaN, Inf, or <= 0).")
        cleaned = np.where(bad_mask, 0.01, lots)  # replace bad lots with min lot 0.01
        return cleaned
    finally:
        # 4. Runs EVERY TIME (whether try failed or succeeded)
        print("[TRACE] clean_lot_sizes finished.\n")


# Test 1: Dirty numbers (NaN, Inf, 0, negative)
print("Result 1:", clean_lot_sizes([0.5, np.nan, 0.0, -2.0, np.inf, 1.2]))

# Test 2: Non-numeric garbage
print("Result 2:", clean_lot_sizes(["bad_tick", 0.5]))

# Test 3: Empty list
print("Result 3:", clean_lot_sizes([]))