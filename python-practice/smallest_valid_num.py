
smallest = None

x = int(input("Enter first number: "))

while (x != 0):
    if (x > 0 and x%2 == 0):
        if (smallest is None):
            smallest = x
        elif (x < smallest):
            smallest = x
    x = int(input("Enter next number: "))

if (smallest is not None):
    print(f"Smallest valid number is {smallest}")
else: 
    print("No valid numbers entered")


