# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOGL": 170
}

# Store total investment
total_investment = 0

# Store portfolio details
portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

# Get number of stocks
n = int(input("How many stocks do you want to enter? "))

# Get stock details
for i in range(n):

    stock_name = input("\nEnter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    # Check whether stock exists
    if stock_name in stock_prices:

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        print("Stock Price:", price)
        print("Investment:", investment)

        portfolio.append(
            f"{stock_name} - {quantity} shares - {investment}"
        )

    else:
        print("Stock not found!")

# Display total investment
print("\n===== PORTFOLIO SUMMARY =====")

for item in portfolio:
    print(item)

print("-----------------------------")
print("Total Investment:", total_investment)

# Option to save the result
choice = input("\nDo you want to save the result? (yes/no): ").lower()

if choice == "yes":

    with open("portfolio.txt", "w") as file:

        file.write("STOCK PORTFOLIO\n\n")

        for item in portfolio:
            file.write(item + "\n")

        file.write("\nTotal Investment: " + str(total_investment))

    print("Portfolio saved successfully!")

print("\nThank you for using Stock Portfolio Tracker!")
