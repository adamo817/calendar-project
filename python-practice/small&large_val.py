largest = None
smallest = None

x = int(input("Enter first number: "))

while x != 0:
    if x > 0 and x%2 == 0:
        if largest is None:
            largest = x
            smallest = x
        else:
            if x > largest:
                largest = x
            if x < smallest:
                smallest = x
    
    x = int(input("Enter next number: "))

if largest is not None:
    print(f"Largest input is {largest} and smallest input is {smallest}")
else:
    print("No valid numbers entered")


