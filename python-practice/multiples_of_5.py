num = int(input("Enter an integer: "))

if num < 5:
    print("No multiples of 5 to print")    
else:
    num -= num%5
    
    total = 0

    for i in range(num, 4, -5):
        print(i, end=" ")
        total += i

    print()
    print(f"Sum is {total}")
       