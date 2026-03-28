x = int(input("Enter a non-negative integer: "))
if x < 0:
    print("Please enter a non-negative integer")
else:
    result = 1
    for i in range(1, x+1):
        if i%2 == x%2:
            result *= i
    print(f"{x}!! = {result}")

    
    
        


