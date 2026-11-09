import numpy as np

start_value = 300_000
start_reserve = 500_000
expected_return = 0.07
volatility = 0.16
operating_reserve = 500_000

start_reserve = 500_000

mean = np.log(1 + expected_return) - (volatility**2)/2


outcomes: list[float] = []
profitable: list[bool] = []
faliures: list[bool] = [] 
values_2033: list[float]= []

reserve_outcomes: list[float] = []
reserve_failiures: list[bool] = []



for sim in range(10_000):
    end_value = start_value
    end_reserve = start_reserve
    fialed = False
    reserve_failed = False

    for year in range(2027, 2043):

        # Applying cashflows 
        if year == 2028:
            end_value += 150_000
    
        # Applying returns
        log_return = np.random.normal(mean, volatility)
        end_value = end_value* np.exp(log_return)

        if year >= 2033:
            if end_reserve >= 50_000:
                end_reserve -= 50_000
            else: 
                reserve_failed = True
                end_reserve = 0

            shortfall = operating_reserve - end_reserve

            if end_value >= shortfall:
                end_value -= shortfall
                end_reserve += shortfall 
            else: 
                end_reserve += end_value 
                end_value = 0
                fialed = True

        if year == 2033:
            values_2033.append(end_value)

    outcomes.append(end_value)
    faliures.append(failed)
    reserve_outcomes.append(end_reserve)
    reserve_failiures.append(reserve_failed)



# Check how many profitable outcomes there were 
for i in outcomes:
    if i < start_value:
        profitable.append(False)
    else:
        profitable.append(True)


mean_value = np.mean(outcomes)
median_value = np.median(outcomes)
profitable_times = np.mean(profitable)
failed_times = np.mean(faliures)
standard_dev = np.std(outcomes)
percentile = np.percentile(outcomes, 10)
mean_2033 = np.mean(values_2033)
percentile_2033 = np.percentile(values_2033, 10)
average_remaining = mean_2033 - operating_reserve
percentile_remaining = percentile_2033 - operating_reserve


print(f"Average portfolio value after 16 years: ${np.mean(outcomes):,.2f}")
print(f"Median portfolio value after 16 years: ${np.median(outcomes):,.2f}")
print(f"Standard deviation: ${np.std(outcomes):,.2f}")
print(f"10th percentile after 16 years: ${np.percentile(outcomes, 10):,.2f}")
print(f"Profitable simulations: {np.mean(profitable):.2%}")
print(f"Simulations that failed: {np.mean(faliures):.2%}")

print(f"\nAverage portfolio value in 2033: ${np.mean(values_2033):,.2f}")
print(f"10th percentile in 2033: ${np.percentile(values_2033, 10):,.2f}")
print(f"Average remaining after reserve: ${np.mean(values_2033) - operating_reserve:,.2f}")
print(f"10th percentile remaining after reserve: ${np.percentile(values_2033, 10) - operating_reserve:,.2f}")

print(f"Operating reserve failure rate: {np.mean(reserve_failiures):.2%}")
