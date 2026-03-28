rate = float(input("Enter interest rate: "))
tax = float(input("Enter capital income tax rate: "))
deposit = int(input("Enter initial deposit: "))
years = int(input("Enter number of years: "))
rate_as_decimal = rate/100
tax_as_decimal = tax/100
account_balance = deposit 


print()

for i in range (1, (years+1), 1):
    account_balance = account_balance * (1 + (rate_as_decimal - (tax_as_decimal*rate_as_decimal)))
    print (f"Year {i}: {account_balance:.2f}")



