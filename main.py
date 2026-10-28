import numpy as np

start_value = 111_000

annual_return = 0
expected_return = 0.07
volatility = 0.16
m = np.log(1 + expected_return) - (volatility**2)/2

outcomes: list[float] = []
profitable: list[bool] = []

for sim in range(10_000):
    end_value = 111_000
    for i in range(1,7):
        log_return = np.random.normal(m, volatility)
        end_value = end_value* np.exp(log_return)
    outcomes.append(end_value)


for i in outcomes:
    if i < start_value:
        profitable.append(False)
    else:
        profitable.append(True)

mean_value = np.mean(outcomes)
median_value = np.median(outcomes)
profitable_times = np.mean(profitable)
standard_dev = np.std(outcomes)
percentile = np.percentile(outcomes, 10)

print(f"Average portfolio value after 6 years: ${mean_value:,.2f}")
print(f"Median portfolio value after 6 years: ${median_value:,.2f}")
print(f"You were profitable {profitable_times:.2%}")
print(f"The standard deviation was {standard_dev:.2f}")
print(f"The 10th percentile of outcomes is {percentile:.2f}")