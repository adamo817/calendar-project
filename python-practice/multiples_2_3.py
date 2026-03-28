num = int(input("Enter a integer: "))

if num < 6:
    print("No valid numbers to print")
else:
    num -= num%6

    total = 0

    for i in range(num, 5, -6):
        print(i, end=" ")
        total += i

    print()
    print(f"Sum is {total}")
    
