def matrix_calculations (entry: float, stop: float, target: float, avr_win_r: float, avr_loss_r: float, risk: float, reward: float, state: str, exit_price: float):
    if state == "long":
        risk_per_unit = entry - stop
        planned_r = (target - entry) / risk_per_unit
        pnl_per_unit = exit_price - entry
    elif state == "short":
        risk_per_unit = stop - entry 
        planned_r = (entry - target) / risk_per_unit 
        pnl_per_unit = entry - exit_price 
    else:
        print("state unknown")
    r_multiple = pnl_per_unit / risk_per_unit 
    expectancy_r = (avr_win_r*reward)+(avr_loss_r*risk)
    return risk_per_unit, planned_r, r_multiple, expectancy_r,  pnl_per_unit

if __name__ == "__main__":
    entry = 100
    stop = 105
    target = 85
    avr_win_r = 0.4
    avr_loss_r = 0.6
    risk = -1
    reward = 2
    state = "short"
    exit_price = 90
    risk_per_unit, planned_r, r_multiple, expectancy_r,  pnl_per_unit = matrix_calculations(entry, stop, target, avr_win_r, avr_loss_r, risk, reward, state, exit_price)
    print(f"risk_per_unit: {risk_per_unit}, planned_r: {planned_r}, r_multiple: {r_multiple}, expectancy_r: {expectancy_r: .2f},  pnl_per_unit: {pnl_per_unit}")
