#MRVL monte carlo DCF
###parameters : 
### revenue growth rates, EBIT margins, WACC , TGR , D&A margin, NWC 
### methods : growth rates : normal distribution with mean of 30% , stddev of around 5% 
###EBIT margin : normal distribution with mean of 25% , stddev of around 4.5%
###WACC : normal distribution , mean of 10% , stddev of around 1%
###TGR : normal , mean  3.5% stddev 0.5%
### D&A normal , mean 16% , stddev 2%
### NWC as a function of growth    = growth multiple of 0.43 * growth rate + noise , noise = normal with mean 0 stdddev of 0.02
### 1. build DCF framework 2. create parameters 3. run the DCF 10000 times and get a set of implied share prices 4. plot out the distribution of prices 
###do truncnorm to ensure values remain fair 
### wacc mustnt be lower than tgr 
import numpy as np
base_year_revenue = 8195
base_year_EBIT = 1323
five_year_taxes_ebit_percentage = [0.1,0.1,0.1,0.15,0.15]
base_year_NWC_change = -1491
def dcf(rev,ebit,tax,dna,capex,change_nwc):
    ebiat = ebit-tax
    fcf = ebiat+dna-capex-change_nwc
    return fcf

def nwc(gr):
    return 0.43*gr + np.random.normal(0,0.02)

def calc(fcf_total,present_fcf,wacc,tgr):
    t_value = (present_fcf*(1+tgr))/(wacc-tgr)
    present_t = t_value/((1+wacc)**5)
    ev = fcf_total+present_t
    equity_val = ev + 2639-4471
    return equity_val/874

def monte_carlo(wacc,tgr):
    prices = []
    last_rev = base_year_revenue
    fcf_total = 0
    growth_rate = np.clip(np.random.normal(0.3,0.05),0.20,0.70)
    ebit_margin = np.clip(np.random.normal(0.25,0.045),0.05,0.55)
    dna_margin = np.clip(np.random.normal(0.16,0.02),0.08,0.25)
    for i in range (1,6):
        revenue = (1+growth_rate)*last_rev
        nwc_change = nwc(growth_rate)*revenue
        ebit = ebit_margin*revenue
        dna = dna_margin*revenue
        taxes = five_year_taxes_ebit_percentage[i-1]*ebit
        capex = 0.04*revenue
        fcf =  dcf(revenue,ebit,taxes,dna,capex,nwc_change)
        present_fcf = fcf/((1+wacc)**i)
        fcf_total += present_fcf
        last_rev = revenue
        if(i == 5):
            price = calc(fcf_total,fcf,wacc,tgr)
            return price
    return prices

everything = []
def sim():
    num_sims = 10000
    count = 0
    for _ in range (num_sims):
        wacc = np.clip(np.random.normal(0.1,0.01),0.05,0.15)
        tgr = np.clip(np.random.normal(0.035,0.005),0.02,wacc-0.001)
        result = monte_carlo(wacc,tgr)
        count += result
        everything.append(result)

    print(count/num_sims)

sim()

import matplotlib.pyplot as plt

plt.hist(everything, bins=100, edgecolor='none', color='steelblue', alpha=0.7)
plt.axvline(np.mean(everything), color='red', linestyle='--', label=f'Mean: ${np.mean(everything):.2f}')
plt.axvline(99.09, color='orange', linestyle='--', label='Market Price: $99.09')
plt.xlabel('Implied Share Price ($)')
plt.ylabel('Frequency')
plt.title('MRVL DCF Monte Carlo — Distribution of Implied Share Prices')
plt.legend()
plt.show()

# Percentile table
for p in [5, 10, 25, 50, 75, 90, 95]:
    print(f"P{p}: ${np.percentile(everything, p):.2f}")

prob_above = sum(p > 99.09 for p in everything) / len(everything)
print(f"Probability above market price: {prob_above:.1%}")




    
