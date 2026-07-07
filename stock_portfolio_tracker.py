"""
Stock Portfolio Tracker
------------------------
Concepts used: dictionary, input/output, basic arithmetic, file handling (optional)

How it works:
1. A hardcoded dictionary stores stock prices (₹/$ per share).
2. The user enters stock names and quantities one by one.
3. The program looks up the price, calculates the value for each stock,
   and keeps a running total.
4. At the end, it displays a summary and optionally saves it to a .txt or .csv file.
"""

import csv
from datetime import datetime

# ------------------------------------------------------------------
# 1. Hardcoded dictionary of stock prices
# ------------------------------------------------------------------
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 175,
    "MSFT": 420,
    "META": 500,
    "NFLX": 650,
    "INFY": 18,      # example price in $ (ADR) - adjust as needed
    "TCS": 4200,     # example price in ₹
    "RELIANCE": 3000 # example price in ₹
}


def show_available_stocks():
    print("\nAvailable stocks and their prices:")
    print("-" * 35)
    for symbol, price in stock_prices.items():
        print(f"{symbol:<10} : {price}")
    print("-" * 35)


def get_portfolio_input():
    """
    Repeatedly asks the user for stock name + quantity.
    Returns a list of dicts: [{"stock": "AAPL", "qty": 10, "price": 180, "value": 1800}, ...]
    """
    portfolio = []

    print("\nEnter your stock holdings below.")
    print("Type 'done' as the stock name when you're finished.\n")

    while True:
        stock = input("Enter stock name (or 'done' to finish): ").strip().upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print(f"⚠️  '{stock}' not found in price list. Please choose from the available stocks.")
            continue

        qty_input = input(f"Enter quantity of {stock}: ").strip()

        try:
            qty = int(qty_input)
            if qty <= 0:
                print("⚠️  Quantity must be a positive number.")
                continue
        except ValueError:
            print("⚠️  Please enter a valid whole number for quantity.")
            continue

        price = stock_prices[stock]
        value = price * qty

        portfolio.append({
            "stock": stock,
            "qty": qty,
            "price": price,
            "value": value
        })

        print(f"✅ Added: {qty} share(s) of {stock} @ {price} = {value}\n")

    return portfolio


def display_summary(portfolio):
    if not portfolio:
        print("\nNo stocks were entered. Nothing to display.")
        return 0

    print("\n" + "=" * 45)
    print("PORTFOLIO SUMMARY")
    print("=" * 45)
    print(f"{'Stock':<10}{'Qty':<10}{'Price':<10}{'Value':<10}")
    print("-" * 45)

    total_investment = 0
    for entry in portfolio:
        print(f"{entry['stock']:<10}{entry['qty']:<10}{entry['price']:<10}{entry['value']:<10}")
        total_investment += entry["value"]

    print("-" * 45)
    print(f"{'TOTAL INVESTMENT':<30}{total_investment}")
    print("=" * 45)

    return total_investment


def save_to_file(portfolio, total_investment):
    """
    Optional: saves the portfolio summary to a .txt or .csv file.
    """
    choice = input("\nDo you want to save this result to a file? (yes/no): ").strip().lower()

    if choice not in ("yes", "y"):
        print("Result not saved.")
        return

    file_format = input("Save as 'txt' or 'csv'? ").strip().lower()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if file_format == "csv":
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for entry in portfolio:
                writer.writerow([entry["stock"], entry["qty"], entry["price"], entry["value"]])
            writer.writerow([])
            writer.writerow(["Total Investment", "", "", total_investment])
        print(f"✅ Saved as {filename}")

    else:  # default to txt
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, mode="w") as f:
            f.write("PORTFOLIO SUMMARY\n")
            f.write("=" * 45 + "\n")
            f.write(f"{'Stock':<10}{'Qty':<10}{'Price':<10}{'Value':<10}\n")
            f.write("-" * 45 + "\n")
            for entry in portfolio:
                f.write(f"{entry['stock']:<10}{entry['qty']:<10}{entry['price']:<10}{entry['value']:<10}\n")
            f.write("-" * 45 + "\n")
            f.write(f"{'TOTAL INVESTMENT':<30}{total_investment}\n")
        print(f"✅ Saved as {filename}")


def main():
    print("📈 Welcome to the Stock Portfolio Tracker 📈")
    show_available_stocks()

    portfolio = get_portfolio_input()
    total_investment = display_summary(portfolio)

    if portfolio:
        save_to_file(portfolio, total_investment)

    print("\nThank you for using the Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
