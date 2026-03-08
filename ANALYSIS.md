# Results and Analysis 


# 1. Convergence Experiment

## Goal

The first experiment tests a key theoretical prediction from the Black-Scholes model:

> As the hedging interval `dt` becomes smaller, the hedging error should approach zero.

Under ideal Black-Scholes assumptions:

- volatility is constant
- markets are frictionless
- continuous trading is possible
- the model volatility equals the true volatility

In this ideal environment, delta hedging should perfectly replicate the option payoff.

---

## Result

The simulation shows that:

- As `dt` decreases (hedging more frequently),
- the final hedging PnL **converges toward zero**.

![BS vs Market Delta Hedge](figures/convergence_result.png)

*Figure 1: Hedging PnL converges to 0 as dt becomes very small, confirming the BS results*

This happens because the hedge becomes closer to **continuous replication** of the option.

---

## Interpretation

This first novel contribution validates that the my implementation correctly reproduces the fundamental property of Black-Scholes hedging:

- discrete hedging creates error
- continuous hedging eliminates it

However, real markets do **not satisfy the Black-Scholes assumptions**, which motivates my next experiments.

---

# 2. Market Data Experiment (Single Option)

## Setup

The second experiment applies the hedging framework to **real market data**.

Data sources:

- **Stock prices:** MSFT historical prices from Stooq
- **Options data:** OptionMetrics / WRDS dataset
- **Option selected:** Near-ATM MSFT call
- **Strike:** 235
- **Expiration:** Feb 3, 2023

The hedge was run from:
- **Start date:** 2022-12-22
- **End date:** 2023-02-01

For my second contribution, I'll be using two hedging strategies: **Black-Scholes delta hedge** and **Market delta hedge (using delta provided in the dataset)**.

---

## Results

| Metric | Value |
|------|------|
| Final BS hedge PnL | -0.21 |
| Final Market hedge PnL | -1.85 |
| Average BS hedge error | -0.008 |
| Average market hedge error | -0.071 |

![MSFT: BS Hedge vs Market Delta](figures/1_BSvsMarket.png)

*Figure 2: Net PnL of the delta hedge through time for a single MSFT option using both BS delta and Market delta.*

---

## Interpretation

The results show several important discoveries/lessons:

### 1. Hedging is not perfect

Unlike the simulated case (as seen in 1), the hedge **does not converge to zero PnL**.

This is because of 3 main reasons:

- volatility changes over time (IV is not always equal to AV)
- discrete hedging intervals
- bid-ask spreads

---

### 2. Black-Scholes hedge performed slightly better

The Black-Scholes delta hedge produced a final PnL closer to zero.

Why? or Possible Explanations:

- the OptionMetrics delta may incorporate smoothing or adjustments
- the BS delta may be closer to the theoretical hedge under certain conditions

However, it is also important to consider that the difference between the two strategies is relatively small.

---

### 3. Large movements create greater hedge error

From the time-series plot, large price moves in the underlying stock cause sharp movements in the hedged portfolio.

This reflects the well-known limitation (as stated in Wilmott textbook):

> Delta hedging alone cannot fully hedge **gamma risk**.

---

# 3. Market Data Experiment (Multiple Options)

## Setup

The final novel contribution expands my analysis by running the hedge repeatedly across many start dates.

Procedure:

1. For each start date
2. Select an option close to:
   - **ATM**
   - **~30 days to expiration**
3. Run the hedge until near expiration
4. Record final PnL

This resulted in: **191 hedge runs in total**


---

## Distribution of Hedging PnL

The histogram below shows the distribution of final hedging PnL across all runs.

Key observations:

- The distribution is centered near **zero**
- However, it has **wide dispersion**

This confirms that delta hedging is **approximately unbiased but noisy** in practice.

---

## Summary Statistics

| Metric | Value |
|------|------|
| Number of runs | 191 |
| Average BS hedge PnL | -0.58 |
| Average market hedge PnL | -0.63 |
| Average absolute BS hedge PnL | 3.26 |
| Average absolute market hedge PnL | 3.00 |
| Std dev BS hedge PnL | 4.32 |
| Std dev market hedge PnL | 4.01 |

![Distrubution of PnL](figures/2_distributionOfPnL.png)

*Figure 3: Distribution of final hedge PnL across 191 MSFT hedging runs.*

![Final PnL by Start Date](figures/2_finalPnLbystartdate.png)

*Figure 4: Final hedge PnL across different start dates.*

![Average IV vs Final BS PnL](figures/2_AverageIVvsPnL.png)

*Figure 5: Relationship between implied volatiliy and final hedging PnL.*

---

## Interpretation

### 1. Average PnL is close to zero

The mean hedging PnL across many runs is relatively small.

This supports the theoretical result:

> Delta hedging should be approximately neutral on average.

---

### 2. Hedging error remains significant

Even though the average PnL is near zero, the **absolute hedging error is large**.

Typical errors are around: **$3 per option**


This shows:

- discrete hedging
- volatility changes
- jumps in stock prices

---

### 3. Market delta performs similarly

The market delta hedge produced slightly smaller average absolute error, but the difference is small.

This suggests that both delta estimates capture similar hedge behavior.

---

# Relationship Between Volatility and Hedge PnL

The final experiment studies how implied volatility relates to hedge performance.

The scatter plot shows: **Average IV vs final hedge PnL**


Observations:

- No strong linear relationship appears
- Higher IV environments show **greater dispersion of PnL**

This is expected because:

Higher volatility → larger price movements → larger gamma risk → larger hedging errors.

---

# Key Takeaways

### 1. Black-Scholes theory works in simulation

The convergence experiment confirms that:
> As dt -> 0, hedging PnL -> 0 under idea assumptions.

---
### 2. Real markets introduce hedging error

In practice, delta hedging cannot eliminate risk due to:

- stochastic volatility
- jumps
- discrete rebalancing
- transaction costs
- model misspecification

---

### 3. Hedging is unbiased but noisy

Across many runs:

- the average PnL is near zero
- but individual outcomes vary widely

This reflects the real behavior of delta hedging in financial markets. As seen with MSFT.

---

# Possible Extensions

Future work could extend the project by studying:

- gamma hedging
- vega hedging
- better forcasing volatility
- incorporating transaction costs
- intraday hedging
- stochastic volatility models

These extensions would allow further comparison between theoretical models and real market behavior.

---

