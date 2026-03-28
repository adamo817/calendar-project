num = int(input("Enter the integer: "))

if num < 22:
    print("No even numbers to print")
else:
    if num % 2 != 0:
      num -= 1 

    whole = 0

    for i in range(num, 1, -2):
        print(i, end=" ")
        whole += i
        

    print()
    print(f"Sum of even numbers is {whole}")
