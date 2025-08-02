def stock_portfolio():
   
    stock_prices = {
        "RELIANCE": 2800,
        "TCS": 3700,
        "INFY": 1500,
        "HDFC": 2700
    }

    total_investment = 0  

    print("Welcome to Stock Portfolio Tracker!")
    print("Available stocks:", ', '.join(stock_prices.keys()))

    while True:
        stock = input("\nEnter stock name (or 'done' to finish): ").upper()
        
        if stock == "DONE":
            break
        
        if stock not in stock_prices:
            print("Stock not found. Please choose from the available list.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
            total_investment += stock_prices[stock] * quantity
        except ValueError:
            print("Invalid quantity. Please enter a number.")

    print(f"\nTotal Investment Value: ₹{total_investment}")


stock_portfolio()