initial_amount = float(input("Enter your initial investment: "))
interest_rate = float(input("Enter interest rate per year (%): "))
investment_year = float(input("Enter number of years: "))

final_balance = initial_amount * (1 + interest_rate/100) ** investment_year
total_interest = final_balance - initial_amount

print(f"\nFinal Balance: {final_balance:.2f}")
print(f"Total Interest: {total_interest:.2f}")

