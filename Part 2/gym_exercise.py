days = int(input("Enter the number of days of gym visits per year: "))
price = float(input("Enter price for a day pass: "))
year = float(input("Enter yearly membership fee: "))

cheaper = (price * days) - year
cheaper1 = year - (price * days)
print()

if (price * days) < year:
 print(f"Buying day passes is {cheaper1:.2f} cheaper")
elif (price * days) > year:
 print(f"Paying the yearly membership fee is {cheaper:.2f} euros cheaper")
else:
 print("There is no price difference")




