# blackScholes.py
# Author: Krittin Hirunchupong
# Purpose: the following set of functions will be used to compute the Black-Scholes Formula (using d1 and d2 terms)


#import all the libraries needed
import numpy as np
import pandas as pd
import math
import matplotlib.pyplot as plt


#this function implements Normal CDF, to find the z-scores when usng Black-Scholes Formula
def normalCDF(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

#find d1 (helper function)
def computeD1(S, K, r, T, sigma):
    #check boundary conditions
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        return float("nan")
    
    numerator = math.log(S/K) + (r + 0.5*sigma*sigma) * T
    denominator = sigma * math.sqrt(T)
    return numerator / denominator

#find d2 (helper function)
def computeD2(d1, T, sigma):
    #check boundary conditions
    if T <= 0 or sigma <= 0:
        return float("nan")
    
    return d1 - sigma * math.sqrt(T)

#this is the general BS formula 
def bs_callprice(S, K, r, T, sigma):
    #check boundary conditions: in this case the value will be just the intrinsic value at expiry
    if T <= 0:
        return max(S - K, 0.0)
    
    d1 = computeD1(S, K, r, T, sigma)
    d2 = computeD2(d1, T, sigma)

    discountedStrike = K * math.exp(-r * T)
    return S * normalCDF(d1) - discountedStrike * normalCDF(d2)

#this function find the Call option delta
def bs_calldelta(S, K, r, T, sigma):
    #check boundary conditions: in this case, delta is a step function at expiry
    if T <= 0:
        return 1.0 if S > K else 0.0
    
    d1 = computeD1(S, K, r, T, sigma)
    return normalCDF(d1)


#TESTING: based on online BS calculator,this exact input should result in an option price of 10.45058 and delta of 0.63683
if __name__ == "__main__":
    S = 100
    K = 100
    r = 0.05
    T = 1.0
    sigma = 0.2

    d1 = computeD1(S, K, r, T, sigma)
    d2 = computeD2(d1, T, sigma)
    price = bs_callprice(S, K, r, T, sigma)
    delta = bs_calldelta(S, K, r, T, sigma)

    print("Testing blackScholes.py")
    print("d1 =", d1)
    print("d2 =", d2)
    print("call price =", price)
    print("call delta =", delta)
