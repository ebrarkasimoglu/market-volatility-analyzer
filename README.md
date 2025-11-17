# Market Volatility Analyzer (Python)

This is a small Python project that analyzes how much a market price moves over time.  
The script reads daily prices from a CSV file, calculates daily returns and uses them to estimate a simple volatility value. Based on this value, it assigns a rough risk level: `LOW`, `MEDIUM` or `HIGH`.

The goal of this project is to practice working with time series data and to connect basic Python skills with a simple risk perspective.

---

## How it works

- reads price data from `data/prices.csv`
- calculates daily percentage changes between prices
- computes volatility using a basic standard deviation formula
- classifies the result into one of three risk levels:
  - `LOW`
  - `MEDIUM`
  - `HIGH`
- prints a short summary to the console

