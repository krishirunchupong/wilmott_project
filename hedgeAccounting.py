# hedgeAccounting.py
# Author: Krittin Hirunchupong
# Purpose: This file contains the core functions to help "replicate" the Wilmott Spreadsheet

#import libraries
import math
import numpy as np

#this function creates arrays that match Wilmott spreadsheet columns
def computeDeltaHedgeTable(S, optionValue, delta, r, dt):
    n = len(S)
    growth = math.exp(r * dt)

    portfolioPlus = np.zeros(n)
    cashflow = np.zeros(n)
    balance = np.zeros(n)
    netPosition = np.zeros(n)
    hedgeError = np.full(n, float("nan"))
    portfolioMinus = np.full(n, float("nan"))

    #portfolio
    for i in range(n):
        portfolioPlus[i] = optionValue[i] - delta[i] * S[i]

    #initial balance
    balance[0] = -portfolioPlus[0]

    #rebalance and calculate new values each ste
    for i in range(1, n):
        cashflow[i] = (delta[i] - delta[i - 1]) * S[i]
        balance[i] = balance[i - 1] * growth + cashflow[i]

    #MTM position
    for i in range(n):
        netPosition[i] = balance[i] - delta[i] * S[i] + optionValue[i]

    for i in range(1, n):
        hedgeError[i] = netPosition[i] - netPosition[i - 1]
        portfolioMinus[i] = portfolioPlus[i - 1] * growth + hedgeError[i]

    return {
        "portfolioMinus": portfolioMinus,
        "portfolioPlus": portfolioPlus,
        "cashflow": cashflow,
        "balance": balance,
        "netPosition": netPosition,
        "hedgeError": hedgeError
    }