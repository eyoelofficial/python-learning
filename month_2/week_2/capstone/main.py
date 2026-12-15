import numpy as np
from engin import TradingMathEngine

engine = TradingMathEngine(initial_capital=20000.0)
rng = np.random.default_rng(44)
arr1 = rng.random(3)
arr2 = rng.random(3)
result = engine.run(arr1, arr2)
print(f"main: {result}")
