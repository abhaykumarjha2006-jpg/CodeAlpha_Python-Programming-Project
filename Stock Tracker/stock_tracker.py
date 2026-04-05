#!/usr/bin/env python3
# ============================================================
#   Stock Portfolio Tracker
#   Concepts: dictionary, input/output, arithmetic, file I/O
# ============================================================

import csv
import os
from datetime import datetime

# ------------------------------------------------------------------
# 1. HARDCODED STOCK PRICE DICTIONARY  (price per share in USD)
# ------------------------------------------------------------------
STOCK_PRICES = {
    "AAPL":  189.30,   # Apple
    "GOOGL": 175.50,   # Alphabet (Google)
    "MSFT":  415.20,   # Microsoft
    "AMZN":  185.70,   # Amazon
    "TSLA":  175.00,   # Tesla
    "NVDA":  875.40,   # NVIDIA
    "META":  505.00,   # Meta
    "NFLX":  645.80,   # Netflix
    "RELIANCE": 29.50, # Reliance Industries (USD equiv.)
    "TCS":   43.20,    # Tata Consultancy Services
}

# ------------------------------------------------------------------
# 2. HELPER FUNCTIONS
# ------------------------------------------------------------------

def show_available_stocks():
    """Display all stocks available in the price dictionary."""
    print("\n" + "=" * 45)
    print(f"  {'TICKER':<10} {'COMPANY / NOTE':<22} {'PRICE (USD)':>10}")
    print("=" * 45)
    names = {
        "AAPL": "Apple", "GOOGL": "Alphabet (Google)", "MSFT": "Microsoft",
        "AMZN": "Amazon", "TSLA": "Tesla", "NVDA": "NVIDIA",
        "META": "Meta", "NFLX": "Netflix",
        "RELIANCE": "Reliance Ind.", "TCS": "TCS",
    }
    for ticker, price in STOCK_PRICES.items():
        print(f"  {ticker:<10} {names.get(ticker, ''):<22} ${price:>9.2f}")
    print("=" * 45)


def get_portfolio_from_user():
    """Interactively collect stock name + quantity from the user."""
    portfolio = {}   # { ticker: quantity }
    print("\nEnter your stocks. Type 'DONE' when finished.\n")

    while True:
        ticker = input("  Enter Stock ticker (e.g. AAPL) or 'DONE': ").strip().upper()

        if ticker == "DONE":
            break

        if ticker not in STOCK_PRICES:
            print(f"  ⚠  '{ticker}' not found. Please choose from the list above.\n")
            continue

        try:
            qty = float(input(f"  Quantity of {ticker}: ").strip())
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("  ⚠  Please enter a positive number.\n")
            continue

        # Accumulate if the same ticker is entered twice
        portfolio[ticker] = portfolio.get(ticker, 0) + qty
        print(f"  ✓  Added {qty} × {ticker}\n")

    return portfolio


def calculate_portfolio(portfolio):
    """
    Given {ticker: quantity}, return a list of result rows and the grand total.

    Each row: (ticker, quantity, price_per_share, total_value)
    """
    rows = []
    grand_total = 0.0

    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        total = price * qty
        grand_total += total
        rows.append((ticker, qty, price, total))

    # Sort by total value descending so the biggest holdings appear first
    rows.sort(key=lambda r: r[3], reverse=True)
    return rows, grand_total


def display_results(rows, grand_total):
    """Print a formatted portfolio summary to the console."""
    print("\n" + "=" * 62)
    print("  PORTFOLIO SUMMARY")
    print("=" * 62)
    print(f"  {'TICKER':<8} {'QTY':>8} {'PRICE/SH':>12} {'TOTAL VALUE':>14}")
    print("-" * 62)
    for ticker, qty, price, total in rows:
        print(f"  {ticker:<8} {qty:>8.2f} ${price:>11.2f} ${total:>13.2f}")
    print("=" * 62)
    print(f"  {'GRAND TOTAL':>42}  ${grand_total:>13.2f}")
    print("=" * 62)


# ------------------------------------------------------------------
# 3. FILE SAVING FUNCTIONS
# ------------------------------------------------------------------

def save_as_txt(rows, grand_total, filename="portfolio_report.txt"):
    """Save the portfolio report as a plain-text file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    path = os.path.join(os.getcwd(), filename)

    with open(path, "w") as f:
        f.write("STOCK PORTFOLIO REPORT\n")
        f.write(f"Generated : {timestamp}\n")
        f.write("=" * 62 + "\n")
        f.write(f"{'TICKER':<8} {'QTY':>8} {'PRICE/SH':>12} {'TOTAL VALUE':>14}\n")
        f.write("-" * 62 + "\n")
        for ticker, qty, price, total in rows:
            f.write(f"{ticker:<8} {qty:>8.2f} ${price:>11.2f} ${total:>13.2f}\n")
        f.write("=" * 62 + "\n")
        f.write(f"{'GRAND TOTAL':>42}  ${grand_total:>13.2f}\n")

    print(f"\n  ✓  TXT report saved → {path}")


def save_as_csv(rows, grand_total, filename="portfolio_report.csv"):
    """Save the portfolio report as a CSV file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    path = os.path.join(os.getcwd(), filename)

    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Report Generated", timestamp])
        writer.writerow([])                                    # blank separator
        writer.writerow(["Ticker", "Quantity", "Price/Share (USD)", "Total Value (USD)"])
        for ticker, qty, price, total in rows:
            writer.writerow([ticker, qty, f"{price:.2f}", f"{total:.2f}"])
        writer.writerow([])
        writer.writerow(["GRAND TOTAL", "", "", f"{grand_total:.2f}"])

    print(f"  ✓  CSV report saved → {path}")


# ------------------------------------------------------------------
# 4. MAIN PROGRAM
# ------------------------------------------------------------------

def main():
    print("\n╔══════════════════════════════════╗")
    print("║   STOCK PORTFOLIO TRACKER  📈    ║")
    print("╚══════════════════════════════════╝")

    show_available_stocks()

    try:
        portfolio = get_portfolio_from_user()
    except EOFError:
        print("\n\n  Input interrupted. Exiting.")
        return

    if not portfolio:
        print("\n  No stocks entered. Exiting.\n")
        return

    rows, grand_total = calculate_portfolio(portfolio)
    display_results(rows, grand_total)

    # ---------- Optional file saving ----------
    print("\nWould you like to save the report?")
    print("  1 → Save as TXT")
    print("  2 → Save as CSV")
    print("  3 → Save both")
    print("  4 → Skip")

    choice = input("\nYour choice (1/2/3/4): ").strip()

    if choice == "1":
        save_as_txt(rows, grand_total)
    elif choice == "2":
        save_as_csv(rows, grand_total)
    elif choice == "3":
        save_as_txt(rows, grand_total)
        save_as_csv(rows, grand_total)
    else:
        print("\n  Report not saved.")

    print("\n  Thank you for using Stock Portfolio Tracker! 👋\n")


# ------------------------------------------------------------------
# Entry point
# ------------------------------------------------------------------
if __name__ == "__main__":
    main()
