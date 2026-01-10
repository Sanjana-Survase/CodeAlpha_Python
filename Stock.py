# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 130
}

total_investment = 0
portfolio = []

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found. Please choose from the available list.")
        continue

    quantity = int(input("Enter quantity: "))

    price = stock_prices[stock_name]
    investment = price * quantity
    total_investment += investment

    portfolio.append((stock_name, quantity, price, investment))

    print(f"Added {quantity} shares of {stock_name}")

# Display result
print("\n--- Portfolio Summary ---")
for stock in portfolio:
    print(f"{stock[0]} | Qty: {stock[1]} | Price: {stock[2]} | Value: {stock[3]}")

print("\nTotal Investment Value:", total_investment)

# Optional: Save to file
save = input("\nDo you want to save the result to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for stock in portfolio:
            file.write(f"{stock[0]}, {stock[1]}, {stock[2]}, {stock[3]}\n")
        file.write(f"\nTotal Investment: {total_investment}")

    print("Portfolio saved to portfolio.txt")
