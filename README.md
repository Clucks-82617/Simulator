# Monte Carlo Investment Simulator

## Overview

This project was developed as part of the Wharton Global High School Investment Competition. It uses a Monte Carlo simulation to model how an investment portfolio could perform over a 16-year period (2027–2042).

The aim was to explore how different sequences of investment returns could affect the portfolio's final value, particularly when accounting for expenses and operating reserve requirements.

The simulation runs 10,000 iterations, each using a different sequence of randomly generated annual returns.

## How the Simulation Works

Each iteration follows the portfolio over the 16-year period, taking into account:

- An initial investment of $300,000.
- An additional contribution of $150,000 in 2028.
- Annual investment returns.
- Operating expenses and reserve withdrawals.
- The possibility of the portfolio running out of funds.

At the end of each iteration, the final portfolio value is recorded. This makes it possible to compare the outcomes across all 10,000 simulations.

## Mathematical Model

Investment returns are generated using a normal distribution of log returns. I chose this approach because it models returns multiplicatively, rather than simply adding a fixed amount each year.

The annual log return is modelled as:

```math
\ln(1+R_t) \sim N(\mu,\sigma^2)
```

Where:

- $R_t$ is the annual investment return.
- $\mu$ is the mean of the log-return distribution.
- $\sigma$ is the annual volatility.

The parameters are adjusted to give an expected annual return of 7% and a volatility of 16%.

## Key Parameters

| Parameter | Value |
|---|---:|
| Initial portfolio | $300,000 |
| Initial reserve | $500,000 |
| Expected annual return | 7% |
| Annual volatility | 16% |
| Number of simulations | 10,000 |
| Simulation period | 2027–2042 |

## Results

The results are used to examine how the portfolio performs across different market conditions.

The main statistics calculated include:

- Mean and median final portfolio value.
- Percentiles of final portfolio values.
- Probability of portfolio failure.
- Distribution of successful outcomes.

### Visualisations

<img width="969" height="488" alt="image" src="https://github.com/user-attachments/assets/63e45164-fb85-419f-834f-114956019059" />
<img width="932" height="481" alt="image" src="https://github.com/user-attachments/assets/d8c9cb62-8244-4a63-8756-bcec994a75a2" />


## Technologies Used

- **Python** – main programming language.
- **NumPy** – generating random returns and performing calculations across simulations.
- **Matplotlib** – displaying the results.

## Running the Project

Install:

```bash
pip install numpy matplotlib
