import math
from scipy.stats import norm

def main():
    print()
    print("Black-Scholes Option Calculator")
    print()

    S = float(input("Current Stock Price ($): "))
    K = float(input("Strike Price ($): "))
    T = float(input("Time to Expiration (years): "))
    r = float(input("Risk-Free Interest Rate (%): ")) / 100
    sigma = float(input("Volatility (%): ")) / 100

    if S <= 0:
        print("Current Stock Price must be above zero. ")
        return
    if K <=0: 
        print("Strike Price must be above zero. ")
        return
    if T <= 0:
        print("Time to Expiration must be above zero. ")
        return
    if r < 0:
        print("Risk-Free Interest Rate must be zero or above zero. ")
        return
    if sigma <= 0:
        print("Volatility must be above zero. ")
        return

    d1 = (math.log(S/K) + (r + sigma ** 2 / 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * (math.sqrt(T))

    Nd1 = norm.cdf(d1)
    Nd2 = norm.cdf(d2)
    negNd1 = norm.cdf(-d1)
    negNd2 = norm.cdf(-d2)

    C = S * Nd1 - K * math.exp(-r*T) * Nd2
    P = K * math.exp(-r*T) * negNd2 - S * negNd1

    choice = input("Option Type (Call/Put): ").lower()

    return choice, S, K, T, r, sigma, d1, d2, C, P
        
results = main()


def print_report(choice, S, K, T, r, sigma, d1, d2, C, P):
    print("Black-Scholes Option Calculator")
    print()
    print(f"Option Type: {choice}")
    print()
    print(f"Stock Price: ${S:.2f}")
    print(f"Strike Price: ${K:.2f}")
    print(f"Time: {T} years")
    print(f"Risk-Free Rate: {r * 100}%")
    print(f"Volatility: {sigma * 100}%")
    print()
    print(f"d1: {d1:.4f}")
    print(f"d2: {d2:.4f}")
    print()
    if choice == "call":
        print(f"Call Option Price: ${C:.2f}")
    elif choice == "put":
        print(f"Put Option Price: ${P:.2f}")
    else:
        print('Invalid option type. Please enter "Call" or "Put".')
        return
    print()
    print("This calculator uses the Black-Scholes theoretical model. Actual market option prices may differ.")
    print()

if results:
    print_report(*results)