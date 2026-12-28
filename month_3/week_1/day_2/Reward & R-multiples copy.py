import math

class Trade:
    
    def __init__(self,
                 entry: float,
                 stop: float,
                 target: float,
                 avr_win_r: float,
                 avr_loss_r: float,
                 risk: float,
                 reward: float,
                 state: str,
                 exit_price: float,
                 ) -> None:
        if state not in("long", "short"): raise ValueError(f"Invalid state {state}")
        price = (entry, stop, target, exit_price)
        if not all(
            math.isfinite(x) and x>0
            for x in price
        ): raise ValueError("All inputs must be finite and > 0")
        other_nums = (avr_win_r, avr_loss_r)
        if not all( math.isfinite(x) and x >0  for x in other_nums): raise ValueError("Expectancy inputs must be finite")
        self.entry = entry
        self.stop = stop
        self.target = target
        self.avr_win_r = avr_win_r
        self.avr_loss_r = avr_loss_r
        self.risk = risk
        self.reward = reward
        self.state = state
        self.exit_price = exit_price
    @property
    def risk_per_unit(self) -> float:
        return  self.entry - self.stop if self.state == "long" else self.stop - self.entry
    @property
    def planned_r(self) -> float:
        return (self.target - self.entry) / self.risk_per_unit if self.state == "long" else (self.entry - self.target) / self.risk_per_unit
    @property
    def pnl_per_unit(self) -> float:
        return self.exit_price - self.entry if self.state == "long" else self.entry - self.exit_price
    @property
    def r_multiple(self) -> float:
        return self.pnl_per_unit / self.risk_per_unit
    @property
    def expectancy_r(self) -> float:
        return (self.avr_win_r*self.reward)+(self.avr_loss_r*self.risk)

        
if __name__ == "__main__":
   t = Trade( 
       entry = 100,
        stop = 105,
        target = 85,
        avr_win_r = 0.4,
        avr_loss_r = 0.6,
        risk = -1,
        reward = 2,
        state = "short",
        exit_price = 90)
print(f"risk_per_unit: {t.risk_per_unit}, planned_r: {t.planned_r}, r_multiple: {t.r_multiple}, expectancy_r: {t.expectancy_r: .2f},  pnl_per_unit: {t.pnl_per_unit}")
