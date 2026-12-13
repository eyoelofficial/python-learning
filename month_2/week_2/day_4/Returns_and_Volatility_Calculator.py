import numpy as np


def diff_np():
    views = np.array([
        10,20,11,15,50,99,1
    ])
    change =np.diff(views)
    pct_change = change/views[:-1]
    # if array = [1,2,3,4] np.diff does [2-1,3-2,4,3]
    return views,change,pct_change

def log_np():
    ratios = np.array([1.10, 0.95, 1.08])
    log_shifts = np.log(ratios)
    return ratios,log_shifts

def Aggregations():
    hours = np.array([6.0, 8.5, 5.0, 9.0, 7.5])
    mean = np.mean(hours) # avearage
    standard_deviation = np.std(hours) 
    minimum = np.min(hours)
    maximum =np.max(hours)
    return mean, standard_deviation, minimum,maximum

def cum():
    growth_factor = np.array([1.05, 0.98, 1.10, 1.08,])
    starting_pool = 1000.0
    comulative_sum = np.cumsum(growth_factor) # for arrray = [a,b,c] np.cumsum = [a,a+b,a+b+c]
    comulative_prod = np.cumprod(growth_factor) # for arrray = [a,b,c] np.cumprod = [a,a*b,a*b*c]
    curve = starting_pool * comulative_prod
    return comulative_sum,comulative_prod,curve


def view():
    views,change,pct_change = diff_np()
    print(f"views: {views}, change: {change} , pct_change: {pct_change}")
    ratios,log_shifts = log_np()
    print(f" ratios: {ratios}, log shift: {log_shifts}")
    mean, standard_deviation, minimum,maximum = Aggregations()
    print(f"mean: {mean} ,standard deviation: {standard_deviation} ,minimum: {minimum} , maximum: {maximum}")
    comulative_sum,comulative_prod,curve = cum()
    print(f"comulative sum: {comulative_sum} ,comulative product: {comulative_prod} ,curve: {curve}")
view()