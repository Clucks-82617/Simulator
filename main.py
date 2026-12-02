import numpy as np
import matplotlib.pyplot as plt

# Assumptions

start_value = 300_000   
expected_return = 0.07
volatility = 0.16
reserve = 0
operating_reserve = 0
reserve_return = 0.04

# mean of the log returns
mean = np.log(1 + expected_return) - (volatility**2)/2


failures: list[bool] = [] # sim fails if portfolio < 500k at 2033
values_2033: list[float]= [] # portfolio at the start of 2033 before reserve taken out
final_values: list[float] = [] # portfolio at the end

for i in range(10):
    operating_reserve += 50_000 / (1+reserve_return)**i

for sim in range(10_000):
    portfolio = start_value
    reserve = 0
    failed = False
    reserve_failed = False

    for year in range(2027, 2043):

        # 150k contribution
        if year == 2028:
            portfolio += 150_000

    
        # operating reserve (from portfolio)    
        if year == 2033:
            values_2033.append(portfolio)
            if portfolio >= operating_reserve:
                portfolio -= operating_reserve
                reserve = operating_reserve
            else: 
                failed = True
                portfolio = 0
                break

        # operating payment
        if year >= 2033:
            reserve -= min(reserve, 50_000)


        # returns on anything left over
        log_return = np.random.normal(mean, volatility)
        portfolio = portfolio * np.exp(log_return)

        reserve = reserve * (1 + reserve_return)
    
    final_values.append(portfolio)
    failures.append(failed)    


values_2033 = np.array(values_2033)
failures = np.array(failures)
final_values = np.array(final_values)

sucessful_final_values = final_values[~failures] # bool indexing to keep only keep entries that were successful

available = np.maximum(values_2033 - operating_reserve, 0) # max money laura can give to the facility (in 2033)

print(f"Operating reserve needed (reserve earns {reserve_return:.0%}): ${operating_reserve:,.0f}")
print(f"Reserve full in 2033: {1 - np.mean(failures):.2%}")
print(f"Simulations that failed: {np.mean(failures):.2%}")
 
print("\nPortfolio at start of 2033 (before reserve):")
print(f"Mean: ${np.mean(values_2033):,.0f}")
for p in (5, 10, 50, 90):
    print(f"{p}th percentile: ${np.percentile(values_2033, p):,.0f}")
 
print("\nMoney available for the facility after the reserve (0 if reserve not successful):")
for p in (5, 10, 25, 50, 75, 90, 95):
    print(f"{p}th percentile: ${np.percentile(available, p):,.0f}")
 
print("\nChance the facility contribution is at least:")
for x in (50_000, 100_000, 150_000, 200_000):
    print(f"${x:,}: {np.mean(available >= x):.1%}")
 
print(f"\nFinal portfolio value in 2042 (successful simulations only):")
print(f"Mean: ${np.mean(sucessful_final_values):,.0f}")
print(f"Median: ${np.median(sucessful_final_values):,.0f}")
print(f"10th percentile: ${np.percentile(sucessful_final_values, 10):,.0f}")
 
# Graph 1: portfolio value in 2033 vs  reserve
plt.figure(figsize=(10, 5))
plt.hist(values_2033 / 1_000_000, bins=50, edgecolor="black")
plt.title("Portfolio Value in 2033 (before reserve)")
plt.xlabel("Portfolio value ($ millions)")
plt.ylabel("Number of simulations")
plt.grid(axis="y", alpha=0.3)
plt.show()


# Graph 2: final portfolio distribution
plt.figure(figsize=(10, 5))
plt.hist(sucessful_final_values / 1_000_000, bins=50, edgecolor="black")
plt.title("Distribution of Final Portfolio Values (reserve full)")
plt.xlabel("Total wealth ($ millions)")
plt.ylabel("Number of simulations")
plt.grid(axis="y", alpha=0.3)
plt.show()
