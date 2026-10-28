import numpy as np

start_value = 300_000

annual_return = 0
expected_return = 0.07
volatility = 0.16
operating_reserve = 500_000

m = np.log(1 + expected_return) - (volatility**2)/2

outcomes: list[float] = []
profitable: list[bool] = []
faliures: list[bool] = [] 
values_2033: list[float]= []


for sim in range(10_000):
    end_value = 300_000
    failed = False
    for year in range(2027, 2043):
        # Applying cashflows 
        if year == 2028:
            end_value += 150_000
        elif year >=  2033:
            end_value -= 50_000
            if end_value < 0:
                failed = True   
        if year == 2033:
            values_2033.append(end_value)
    
        log_return = np.random.normal(m, volatility)
        end_value = end_value* np.exp(log_return)
        
    outcomes.append(end_value)
    faliures.append(failed)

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

print(f"Average portfolio value after 16 years: ${mean_value:,.2f}")
print(f"Median portfolio value after 16 years: ${median_value:,.2f}")
print(f"Average portfolio value in 2033: ${mean_2033:,.2f}")
print(f"The 10th percentile of outcomes in 2033 is {percentile_2033:,.2f}")
print(f"You were profitable {profitable_times:.2%}")
print(f"The standard deviation was {standard_dev:.2f}")
print(f"The 10th percentile of outcomes is {percentile:.2f}")
print(f"Average remaining after 2033: ${average_remaining:,.2f}")
print(f"The 10th percentile of remaining values is {percentile_remaining:,.2f}")
print(f"Failed {failed_times:.2%} of the time")