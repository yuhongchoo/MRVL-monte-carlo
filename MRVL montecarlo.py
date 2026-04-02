import numpy as np
import math
import yfinance as yf

mrvl = yf.Ticker("MRVL")
hist = mrvl.history(period = "5y")

prices = hist.Close.values
logret = []
for i in range (1,len(prices)):
    k = np.log(prices[i]/prices[i-1])
    logret.append(k)
meanlogret = np.mean(logret)
stddevlogret = np.std(logret)
dt = 1/252
#geometric brownian motion RR 
def monte_carlo():
    futprices = []
    for _ in range(252*5):
        if not futprices:
            lastprice = prices[-1]
        else:
            lastprice = futprices[-1]
        epsilon = np.random.normal(0,1)
        k = (meanlogret - 0.5 * stddevlogret**2) * dt + stddevlogret * np.sqrt(dt) * epsilon
        thisprice = lastprice*np.power(np.e,k)
        futprices.append(thisprice)
    return futprices[-1]

num_sims = 10000
final_prices = []
for _ in range(num_sims):
    final_prices.append(monte_carlo())
expected_price = np.mean(final_prices)
print(expected_price)


