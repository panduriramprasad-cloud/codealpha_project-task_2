def track_portfolio():
    # Hardcoded dictionary for stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 140,
        "MSFT": 400,
        "AMZN": 170
    }
    
    portfolio = {}
    total_investment = 0.0

    print("--- Stock Portfolio Tracker ---")
    print("Available stocks and prices:", stock_prices)
    
    while True:
        ticker = input("\nEnter stock ticker (or type 'done' to finish): ").upper()
        
        if ticker == 'DONE':
            break
            
        if ticker not in stock_prices:
            print("Stock not found in our database. Please try again.")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {ticker}: "))
            if quantity < 0:
                print("Quantity cannot be negative.")
                continue
                
            # Update portfolio and total investment
            portfolio[ticker] = portfolio.get(ticker, 0) + quantity
            
        except ValueError:
            print("Invalid input. Please enter a whole number for quantity.")

    # Calculate totals and prepare output string
    output_lines = ["\n--- Your Portfolio Summary ---"]
    
    for stock, qty in portfolio.items():
        value = qty * stock_prices[stock]
        total_investment += value
        output_lines.append(f"{stock}: {qty} shares @ ${stock_prices[stock]} = ${value}")
        
    output_lines.append(f"\nTotal Investment Value: ${total_investment}")
    
    # Display to console
    final_output = "\n".join(output_lines)
    print(final_output)
    
    # Optional: Save to a .txt file
    save_option = input("\nWould you like to save this summary to a file? (y/n): ").lower()
    if save_option == 'y':
        with open("portfolio_summary.txt", "w") as file:
            file.write(final_output)
        print("Summary saved to 'portfolio_summary.txt'.")

if __name__ == "__main__":
    track_portfolio()
