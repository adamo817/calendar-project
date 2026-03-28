largest = None

x = int(input("Enter first number: "))

while (x != 0):
    if (x > 0 and x%2 == 0):
        if (largest is None):
            largest = x
        elif (x > largest):
            largest = x

    x = int(input("Enter next number: "))

if (largest is not None):
    print(f"Largest valid number is {largest}")
else:
    print("No valid numbers entered")

 




    






