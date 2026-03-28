
selling_price = int(input("Enter the car's selling price: "))

if selling_price < 50000:
 bonusB = 0.01 * selling_price
else: 
 bonusB = 0.015 * selling_price

if bonusB < 200:
 bonusB = 200

print(f"The bonus is {bonusB:.2f} euros.")



