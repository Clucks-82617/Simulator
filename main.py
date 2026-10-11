import numpy as np

start_value = 300000

annual_return = 0
expected_return = 0.07
volatility = 0.15

outcomes: list[float] = []
profitable: list[bool] = []

for sim in range(1000):
    end_value = 300000
    for i in range(1,6):
        annual_return = np.random.normal(expected_return, volatility)
        end_value = end_value*(1+annual_return)
    outcomes.append(end_value)


for i in outcomes:
    if i < 300000:
        profitable.append(False)
    else:
        profitable.append(True)

mean_value = np.mean(outcomes)
median_value = np.median(outcomes)
profitable_times = np.mean(profitable)
standard_dev = np.std(outcomes)
percentile = np.percentile(outcomes, 10)

print(f"Average portfolio value after 5 years: ${mean_value:,.2f}")
print(f"Median portfolio value after 5 years: ${median_value:,.2f}")
print(f"You were profitable {profitable_times:.2%}")
print(f"The standard deviation was {standard_dev:.2f}")
print(f"The 10th percentile of outcomes is {percentile:.2f}")