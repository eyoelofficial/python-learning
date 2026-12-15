import numpy as np
from validation import SafeNumericalValidator
from metrics_a41 import metrics

class TradingMathEngine:
    def __init__(self, initial_capital = 10000.0):
        self.initial_capital = float(initial_capital)
        pass

    def run(self, raw_1, raw_2):
        validator = SafeNumericalValidator(raw_1,raw_2)
        cleaned = validator.clean_prices()
        if cleaned is None:
            return None
        cleaned_1, cleaned_2 = cleaned
        return metrics(cleaned_1, cleaned_2,self.initial_capital)
      
if __name__ == "__main__":
    engine = TradingMathEngine(initial_capital=10000.0)
    sample_1 = [100.0, 0.0, np.nan, 50.0, np.inf]
    sample_2 = [105.0, 50.0, 101.0, np.nan, 10.0]
    result = engine.run(sample_1, sample_2)
    print(f"engin: {result}")