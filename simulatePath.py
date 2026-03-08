# simulatePath.py
# Author: Krittin Hirunchupong
# Purpose: This file contains all the functions to generate a GBM sotck path

#import libraries
import math
import numpy as np
import matplotlib.pyplot as plt


def simulateGbmPath(S0, mu, sigmaActual, T, dt, seed=42):
 
    nSteps = int(T / dt)
    rng = np.random.default_rng(seed)
    Z = rng.standard_normal(nSteps)

    S = np.zeros(nSteps + 1)
    S[0] = S0

    for i in range(1, nSteps + 1):
        drift = (mu - 0.5 * sigmaActual * sigmaActual) * dt
        shock = sigmaActual * math.sqrt(dt) * Z[i - 1]
        S[i] = S[i - 1] * math.exp(drift + shock)

    return S


#TESTING FUNCTIONS
#this function generates one path based on the GBM function above
def plotOnePath(S, T):
    """
    Simple plot for one simulated price path.
    S: array of prices
    T: total time in years
    """
    n = len(S) - 1
    times = np.linspace(0, T, n + 1)

    plt.figure()
    plt.plot(times, S)
    plt.title("One GBM Simulated Stock Path")
    plt.xlabel("Time (years)")
    plt.ylabel("Stock Price")
    plt.show()

#this function plots several GBM paths on the same graph
def plotManyPaths(numPaths, S0, mu, sigmaActual, T, dt):
    """
    Plots several GBM paths on the same graph for a visual sanity check.
    """
    plt.figure()

    for i in range(numPaths):
        S = simulateGbmPath(S0, mu, sigmaActual, T, dt, seed=100 + i)
        times = np.linspace(0, T, len(S))
        plt.plot(times, S)

    plt.title(f"{numPaths} GBM Paths (Visual Check)")
    plt.xlabel("Time (years)")
    plt.ylabel("Stock Price")
    plt.show()

#TESTING
if __name__ == "__main__":

    S0 = 100
    mu = 0.3
    sigmaActual = 0.2
    T = 1.0
    dt = 0.01

    S = simulateGbmPath(S0, mu, sigmaActual, T, dt, seed=42)
    plotOnePath(S, T)

    plotManyPaths(numPaths=20, S0=S0, mu=mu, sigmaActual=sigmaActual, T=T, dt=dt)

