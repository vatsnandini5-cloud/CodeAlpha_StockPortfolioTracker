import csv
import sys

# Hardcoded price dictionary (modify/add tickers as needed)
PRICE_DICT = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 300,
    "AMZN": 130
}

def get_int(prompt):
    while True:
        s = input(prompt).strip()
        if s.isdigit():
            return int(s)
        print("Enter a valid whole number.")

def ask_yes_no(prompt):
    ans = input(prompt + " (y/n): ").strip().lower()
    return ans.startswith("y")

def get_stock_price(ticker):
    ticker = ticker.upper()
    if ticker in PRICE_DICT:
        return PRICE_DICT[ticker]
    print(f"Ticker '{ticker}' not found in price dictionary.")
    if ask_yes_no("Would you like to enter the price manually?"):
        while True:
            val = input("Enter price (numeric): ").strip()
            try:
                return float(val)
            except ValueError:
                print("Invalid number. Try again.")
    print("Skipping this ticker.")
    return None

def main():
    print("=== Simple Stock Portfolio Tracker ===")
    portfolio = []  # list of dicts: {ticker, qty, price, value}

    while True:
        ticker = input("Enter ticker (or press Enter to finish): ").strip()
        if not ticker:
            break
        qty = get_int("Quantity: ")
        price = get_stock_price(ticker)
        if price is None:
            continue
        value = price * qty
        portfolio.append({"ticker": ticker.upper(), "qty": qty, "price": price, "value": value})
        print(f"Recorded: {ticker.upper()} × {qty} @ {price} = {value:.2f}")

    if not portfolio:
        print("No stocks entered. Exiting.")
        sys.exit(0)

    total = sum(item["value"] for item in portfolio)
    print("\n--- Portfolio Summary ---")
    for item in portfolio:
        print(f"{item['ticker']:6} | Qty: {item['qty']:3} | Price: {item['price']:8.2f} | Value: {item['value']:10.2f}")
    print(f"TOTAL INVESTMENT: {total:.2f}")

    if ask_yes_no("Save summary to CSV file?"):
        fname = input("Filename (default portfolio.csv): ").strip() or "portfolio.csv"
        try:
            with open(fname, "w", newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Ticker", "Quantity", "Price", "Value"])
                for item in portfolio:
                    writer.writerow([item["ticker"], item["qty"], item["price"], item["value"]])
                writer.writerow([])
                writer.writerow(["TOTAL", "", "", total])
            print(f"Saved to {fname}")
        except Exception as e:
            print("Error saving file:", e)

if __name__ == "__main__":
    main()
