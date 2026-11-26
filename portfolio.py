import csv

# Try importing yfinance for live stock prices
try:
    import yfinance as yf
    LIVE_AVAILABLE = True
except ImportError:
    LIVE_AVAILABLE = False


def get_current_price(symbol):
    """Get live price or ask user manually."""

    if LIVE_AVAILABLE:
        try:
            stock = yf.Ticker(symbol)
            history = stock.history(period="1d")

            if not history.empty:
                price = float(history["Close"].iloc[-1])
                if price > 0:
                    print(f"Live price fetched: $ {price:.2f}")
                    return price
        except Exception:
            pass

    print("Live price unavailable.")
    while True:
        try:
            price = float(input("Enter current price manually ($): "))
            if price > 0:
                return price
            print("Price must be greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


def main():

    portfolio = []

    print("=" * 55)
    print("       STOCK PORTFOLIO PERFORMANCE TRACKER")
    print("=" * 55)

    while True:
        try:
            count = int(input("\nHow many stocks do you want to add? "))
            if count > 0:
                break
            print("Enter at least 1 stock.")
        except ValueError:
            print("Please enter a valid number.")

    for i in range(count):

        print(f"\n--- Stock {i + 1} ---")

        symbol = input("Enter stock ticker (e.g. AAPL): ").strip().upper()

        if not symbol:
            print("Ticker cannot be empty. Try again.")
            continue

        try:
            buy_price = float(input("Enter buying price ($): "))
            quantity = int(input("Enter quantity: "))

            if buy_price <= 0 or quantity <= 0:
                print("Price and quantity must be positive.")
                continue

        except ValueError:
            print("Invalid input. Skipping this stock.")
            continue

        current_price = get_current_price(symbol)

        invested = buy_price * quantity
        current_value = current_price * quantity
        profit_loss = current_value - invested
        percentage = (profit_loss / invested) * 100

        portfolio.append({
            "Ticker": symbol,
            "Buy Price": buy_price,
            "Current Price": current_price,
            "Quantity": quantity,
            "Investment": invested,
            "Current Value": current_value,
            "Profit/Loss": profit_loss,
            "Gain/Loss %": percentage
        })

    if not portfolio:
        print("\nNo valid stocks were added.")
        return

    total_investment = sum(s["Investment"] for s in portfolio)
    total_value = sum(s["Current Value"] for s in portfolio)
    total_profit = total_value - total_investment

    total_percentage = (total_profit / total_investment) * 100

    print("\n" + "=" * 75)
    print("                 PORTFOLIO SUMMARY")
    print("=" * 75)

    print(f"{'Ticker':<10}{'Quantity':<10}{'Investment':<15}"
          f"{'Current Value':<17}{'P/L':<12}")

    print("-" * 75)

    for stock in portfolio:
        print(
            f"{stock['Ticker']:<10}"
            f"{stock['Quantity']:<10}"
            f"{stock['Investment']:<15.2f}"
            f"{stock['Current Value']:<17.2f}"
            f"{stock['Profit/Loss']:<12.2f}"
        )

    print("-" * 75)
    print(f"Total Investment : $ {total_investment:.2f}")
    print(f"Current Value    : $ {total_value:.2f}")
    print(f"Total Profit/Loss: $ {total_profit:.2f}")
    print(f"Gain/Loss        : {total_percentage:.2f}%")

    if total_profit > 0:
        print("Portfolio Status : PROFIT")
    elif total_profit < 0:
        print("Portfolio Status : LOSS")
    else:
        print("Portfolio Status : NO PROFIT, NO LOSS")

    # Save results to CSV file
    filename = "portfolio_summary.csv"

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=portfolio[0].keys()
        )
        writer.writeheader()
        writer.writerows(portfolio)

    print(f"\nReport successfully saved to {filename}")
    print("\nThank you for using Portfolio Tracker!")


if __name__ == "__main__":
    main()