import csv
import math

def load_prices(csv_path):
    # Reads price data from CSV and returns lists
    days = []
    prices = []

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            days.append(int(row["day"]))
            prices.append(float(row["price"]))

    return days, prices


def calculate_daily_returns(prices):
    # Calculates percentage change between days
    returns = []

    for i in range(1, len(prices)):
        today = prices[i]
        yesterday = prices[i - 1]
        if yesterday == 0:
            continue  # avoid division by zero

        daily_return = (today - yesterday) / yesterday
        returns.append(daily_return)

    return returns


def calculate_volatility(returns):
    # Basic standard deviation formula
    if len(returns) == 0:
        return 0.0

    mean = sum(returns) / len(returns)
    squared = [(r - mean) ** 2 for r in returns]
    variance = sum(squared) / len(squared)
    return math.sqrt(variance)


def classify_risk(volatility):
    # Simple threshold-based risk levels
    if volatility < 0.02:
        return "LOW"
    elif volatility < 0.05:
        return "MEDIUM"
    else:
        return "HIGH"


def main():
    csv_path = "data/prices.csv"

    days, prices = load_prices(csv_path)
    returns = calculate_daily_returns(prices)
    volatility = calculate_volatility(returns)
    risk = classify_risk(volatility)

    print("=== Market Volatility Analyzer ===\n")
    print(f"Data points: {len(days)}")
    print(f"Volatility: {volatility:.4f} ({volatility * 100:.2f}%)")
    print(f"Risk Level: {risk}")

    if risk == "LOW":
        print("The market seems calm right now.")
    elif risk == "MEDIUM":
        print("Moderate volatility. Stay alert.")
    else:
        print("High volatility detected. Risk level elevated.")


if __name__ == "__main__":
    main()
