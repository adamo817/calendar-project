try:
 price = float(input("Enter price: "))
 VAT = price * 1.24
 print(f"The price with VAT is {VAT:.2f}")
except ValueError:
 print("Invalid price")