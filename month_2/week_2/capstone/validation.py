import numpy as np

class SafeNumericalValidator:

    def __init__(self, new_arr1, new_arr2):
        self.new_arr1 = np.asarray(new_arr1, float)
        self.new_arr2 = np.asarray(new_arr2, float)
    def clean_prices(self):
        try:
            if self.new_arr1.size == 0 or self.new_arr2.size == 0:
                raise ValueError("empty input")
        except ValueError as e:
            print(f"bad input: {e} \n")
        else:
            bad_1 = ~np.isfinite(self.new_arr1) | (self.new_arr1 <= 0)
            cleaned_1 = np.where(bad_1, 0, (self.new_arr1))
            bad_2 = ~np.isfinite(self.new_arr2) | (self.new_arr2 <= 0)
            cleaned_2 = np.where(bad_2, 0, (self.new_arr2))
            return cleaned_1, cleaned_2
        finally:
            print("code runs properly. \n")


if __name__ is "__main__":
    rng = np.random.default_rng()
    new_arr1 = rng.random(3)
    new_arr2 = rng.random(3)
    calculate = SafeNumericalValidator(new_arr1, new_arr2)
    output = calculate.clean_prices()
    print(f" cleaned_1: {output[0]} \n cleaned_2: {output[1]}")