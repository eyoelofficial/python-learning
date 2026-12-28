import math as mt
def compute_postion_size(account_balance: float, risk_pct:float, entery_price: float, stop_distance: float, Value_per_unit_moved:float):
    risk_budget = account_balance * risk_pct
    risk_per_unit = stop_distance * Value_per_unit_moved
    exact_unit = risk_budget / risk_per_unit
    floored_unit = mt.floor(exact_unit)
    postion_value = floored_unit * entery_price
    actual_max_loss = floored_unit * risk_per_unit
    number_of_shares = risk_budget/ (entery_price-stop_distance)
    total_cash = number_of_shares * entery_price
    return risk_budget, risk_per_unit, exact_unit, floored_unit, postion_value, actual_max_loss, number_of_shares, total_cash

if __name__ == "__main__":
    account_balance = 20000
    risk_pct = 0.01
    entery_price= 100
    stop_distance = 5
    Value_per_unit_moved = 1
    risk_budget, risk_per_unit, exact_unit, floored_unit, postion_value, actual_max_loss, number_of_shares, total_cash =  compute_postion_size(account_balance, risk_pct, entery_price, stop_distance, Value_per_unit_moved)

    print( risk_budget, risk_per_unit, exact_unit, floored_unit, postion_value, actual_max_loss, number_of_shares.__round__(2), total_cash.__round__(2))
