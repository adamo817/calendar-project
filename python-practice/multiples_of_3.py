num = int(input("Enter an integer: "))

if num < 3:
    print ("No multiples of 3 to print")
else:
    if num%3 == 1:
     num -= 1
    elif num%3 == 2:
     num -= 2
    
    total = 0

    for i in range(num, 2, -3):
       print (i, end=" ")
       total += i

    print()
    print(f"Sum is {total}")
     
     
    
       

    