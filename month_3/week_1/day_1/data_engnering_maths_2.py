import math 
from dataclasses import dataclass


@dataclass(frozen=True)
class PositionSpec: 
    account_balance: float
    risk_pct:float
    entery_price: float
    stop_distance: float
    Value_per_unit_moved:float

    def __post_init__(self):
       if not all(
           math.isfinite(x) and x>0
           for x in (self.account_balance, self.risk_pct, self.entery_price, self.stop_distance, self.Value_per_unit_moved)
       ): raise ValueError ("All inputs must be finite and > 0")
       if self.risk_pct > 0.01:
            raise ValueError("risk_pct must be <= 1.0")
        
def compute_postion_size(s: PositionSpec):
    risk_budget = s.account_balance * s.risk_pct
    risk_per_unit = s.stop_distance * s.Value_per_unit_moved
    exact_unit = risk_budget / risk_per_unit
    floored_unit = math.floor(exact_unit)
    postion_value = floored_unit * s.entery_price
    actual_max_loss = floored_unit * risk_per_unit
    return risk_budget, risk_per_unit, exact_unit, floored_unit, postion_value, actual_max_loss

if __name__ == "__main__":
    account_balance = 20000
    risk_pct = 1
    risk_pct = risk_pct/100
    entery_price= 100
    stop_distance = 5
    Value_per_unit_moved = 1
    spec = PositionSpec(account_balance,risk_pct,entery_price,stop_distance,Value_per_unit_moved)
    risk_budget, risk_per_unit, exact_unit, floored_unit, postion_value, actual_max_loss =  compute_postion_size(spec)

    print( risk_budget, risk_per_unit, exact_unit, floored_unit, postion_value, actual_max_loss)
