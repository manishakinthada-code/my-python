stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

total = 0

print(" Stock Portfolio Tracker")

for stock in stocks:
    qty = int(input(f"Enter quantity for {stock}: "))
    total += stocks[stock] * qty

print(" Total Investment Value =", total)
