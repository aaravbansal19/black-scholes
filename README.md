# Black-Scholes Option Calculator

A Python implementation of the **Black-Scholes model** for estimating the theoretical value of European call and put options.

## Overview

This project calculates option prices using the Black-Scholes pricing model. The user provides:

- Current stock price
- Strike price
- Time to expiration
- Risk-free interest rate
- Volatility
- Option type (call or put)

The calculator then computes the Black-Scholes values of **d₁**, **d₂**, and the theoretical option price.

## Black-Scholes Model

### Call Option

$$
C = S N(d_1) - K e^{-rT} N(d_2)
$$

### Put Option

$$
P = K e^{-rT} N(-d_2) - S N(-d_1)
$$

### d₁ and d₂

$$
d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}
$$

$$
d_2 = d_1 - \sigma\sqrt{T}
$$

### Variables

| Variable | Meaning |
|---|---|
| $S$ | Current stock price |
| $K$ | Strike price |
| $T$ | Time to expiration |
| $r$ | Risk-free interest rate |
| $\sigma$ | Volatility |
| $N(x)$ | Standard normal cumulative distribution function |

## Features

- European call option pricing
- European put option pricing
- Calculates $d_1$ and $d_2$
- Input validation
- Accepts different capitalization for `Call` and `Put`
- Displays formatted pricing results
- Command-line interface

## Example

```text
Black-Scholes Option Calculator

Current Stock Price ($): 100
Strike Price ($): 100
Time to Expiration (years): 1
Risk-Free Interest Rate (%): 5
Volatility (%): 20
Option Type (Call/Put): Call

Option Type: call

Stock Price: $100.00
Strike Price: $100.0
Time: 1.0 years
Risk-Free Rate: 5.0%
Volatility: 20.0%

d1: 0.3500
d2: 0.1500

Call Option Price: $10.45
