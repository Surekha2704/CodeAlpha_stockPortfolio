print("===== STOCK PORTFOLIO TRACKER =====")

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 200,
    "AMAZON": 150
}

total_investment = 0

while True:
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))

        stock_price = stocks[stock_name]
        investment = stock_price * quantity

        total_investment += investment

        print(f"{stock_name} investment = ${investment}")

    else:
        print("Stock not found.")

print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment Amount = $", total_investment)
print("Thank you for using Stock Portfolio Tracker!")