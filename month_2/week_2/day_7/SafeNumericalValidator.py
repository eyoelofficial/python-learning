import numpy as np

class SafeNumericalValidator:

    def __init__(self, prev_p, curr_p):
        self.prev_p = np.asarray(prev_p)
        self.curr_p = np.asarray(curr_p)

    def clean_prices(self):
        try:
            self.price_p =np.asarray(self.prev_p, dtype=float)
            self.price_c =np.asarray(self.curr_p, dtype=float)
            if self.price_c.size == 0 or self.price_p.size == 0:
                raise ValueError("empty input")
        except ValueError as e:
            print(f"bad input: {e} \n")
        else:
            bad_p = ~np.isfinite(self.price_p) | (self.price_p <= 0)
            bad_c = ~np.isfinite(self.price_c) | (self.price_c <= 0)
            cleaned_p = np.where(bad_p, 0, (self.price_p))
            cleaned_c = np.where(bad_c, 0, (self.price_c))
            self.safe_set = np.divide(cleaned_c-cleaned_p, cleaned_p, out=np.zeros_like(cleaned_p, float), where=cleaned_p>0,)
            return self.safe_set, cleaned_p, cleaned_c
        finally:
            print("code runs properly. \n")

prev_p = [100.0, 0.0, np.nan, 50.0, np.inf]
curr_p = [105.0, 50.0, 101.0, np.nan, 10.0]

calculate = SafeNumericalValidator(prev_p, curr_p)

output = calculate.clean_prices()

print(f"safe_set: {output[0]} \n cleaned_p: {output[1]} \n cleaned_c: {output[2]}")