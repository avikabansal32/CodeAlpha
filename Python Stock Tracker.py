stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 140,
    "MICRSOFT": 320,
    "AMAZON": 145
}

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

n = int(input("How many different stocks do you own? "))

total = 0
portfolio = [] 

for i in range(n):

    while True:
        stock = input("Enter stock name: ").upper()

        if stock in stock_prices:
            break
        else:
            print("Stock not found. Please choose from the available stocks.")

    quantity = int(input("Enter quantity: "))

    investment = stock_prices[stock] * quantity
    total += investment

    portfolio.append((stock, quantity, stock_prices[stock], investment))

    print(f"{stock}: {quantity} * ${stock_prices[stock]} = ${investment}")

print(f"Total Investment = ${total}")

print("Portfolio saved successfully!")