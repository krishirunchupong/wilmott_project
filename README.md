# Wilmott Project: How to Delta Hedge (Chpt.10)
### Author: Krittin Hirunchupong

## Overview

As per the instructions, this project aims to recreate the Wilmott spreadsheet on delta hedging with **Novel Contributions**. The spreadsheet demonstrates how a call option can be delta hedged over time, and how the hedging profit and loss evolves as the stock price, or implied volatitlity changes.

I structured this project into several modules with distinct functions:  

- `blackScholes.py`
- `data_functions.py`
- `simulatePath.py`
- `hedgeAccounting.py`
- `willmott_replicate.ipynb`
- `contribution1.ipynb`
- `contribution2_3.ipynb`


Then I add three novel contributions:

1. **Convergence experiment:** this test whether hedging PnL approaches 0 as the timestep `dt` gets smaller in the ideal Black-Scholes setting.
2. **Real-data experiment (one option):** use real MSFT option data from WRDS and real MSFT stock prices from Stooq to study delta hedging with actual market data.
3. **Real-data experiment (multiple options):** as an extension to my second contribution, I will run hedges on multiple to see changes in PnL over time.

---

## Project Structure

The project is organized into multiple Python modules with distinct goals in mind:

### Files

#### `blackScholes.py`
Contains the Black-Scholes functions used throughout the project.

Functions included:
- `normalCDF(x)`
- `computeD1(S, K, r, T, sigma)`
- `computeD2(d1, T, sigma)`
- `bs_callprice(S, K, r, T, sigma)`
- `bs_calldelta(S, K, r, T, sigma)`

Purpose:
- Computes theoretical call prices and delta

---

#### `hedgeAccounting.py`
Contains the function that replicates the hedge accounting as seen on the original spreadsheet.

Main function:
- `computeDeltaHedgeTable(S, optionValue, delta, r, dt)`

Purpose:
- updates hedge cashflows
- tracks balance growth at rf rate
- computes hedged portfolio value
- computes net MTM position

---

#### `data_functions.py`
Contains functions for loading and cleaning raw data files, and downloading historical stock data from Stooq.

Main functions:
- `clean_raw_data(filename)`
- `download_stock_prices(ticker, start_date=None, end_date=None)`

Purpose of `clean_raw_data()`:
- loads raw option data exported from WRDS
- converts dates and numerics
- removes unnecessary columns
- creates derived columns such as:
  - `K` = strike price in dollars
  - `option_mid` = midpoint of bid and ask
  - `bid_ask_spread`
  - `days_to_exp`
  - `tau` = T - t

Purpose of `download_stock_prices()`:
- downloads real stock prices from Stooq
- returns a clean dataframe with:
  - `date`
  - `S` (stock price)

---

#### `wilmott_replicate.ipynb`
This is the main notebook that uses the functions from different modules to 'replicate' the wilmott spreadsheet from Chapter 10. 

This notebook:
- imports the Python modules
- calculating Black-Scholes option value
- calculating Black-Scholes delta
- simulating stock price movements
- updating hedge positions over time
- tracking portfolio and cash balance
- recreates the Wilmott spreadsheet logic
---

#### `contribution1.ipynb`
This second notebook highlights my first novel contribution of running a convergence test. The first extension of the spreadsheet is to test whether the final hedging PnL approaches zero as the timestep `dt` becomes very small.

This experiment is run under the ideal Black-Scholes assumptions:
- actual volatility = implied volatility = hedge volatility
- drift = risk-free rate

The project graphs:
- average absolute final PnL versus `dt`

---

#### `contribution2_3.ipynb`
This third notebook highlights my second and third novel contribution of running delta hedging on real MSFT data with one and multiple options.  

This section:
- loads MSFT option data from WRDS
- loads MSFT stock prices from Stooq
- merges stock and option data by date
- selects a real call option near:
  - at-the-money
  - 30 days to expiration
- computes:
  - Black-Scholes price
  - Black-Scholes delta
- compares:
  - hedge using Black-Scholes delta
  - hedge using market delta from OptionMetrics

This allows the project to examine how delta hedging behaves in actual market conditions.

---

## Data Sources

### Simulated Data
For the spreadsheet replication and convergence experiment, stock prices are simulated using a geometric Brownian motion process.

### Real Data
For the empirical contribution, the following real data sources are used:

- **Option data:** WRDS / OptionMetrics
- **Stock price data:** Stooq

Underlying asset used:
- **MSFT (Microsoft)**

---

## AI Usage

AI tools (ChatGPT in particular) were used in some areas of this project. AI assistance was used for:

- suggesting more efficient code structures 
- help debug code and to cleanly structure graphs (as I am more familiar with Java)
- improving documentation and Markdown formatting

All core implementation, including: 

- Black-Scholes pricing functions
- Hedging accounting logic
- Data Cleaning
- Analysis and Interpretation of "Novel Contributions"

was written, verified, and tested solely by the author.
