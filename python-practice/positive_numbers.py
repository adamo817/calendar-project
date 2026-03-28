
total = 0
count = 0

x = float(input("Enter first number: "))
while (x != 0):
    if (x > 0):
      total += x
      count += 1
    x = float(input("Enter next number: "))

if (count > 0):
    avg = total / count
    print(f"Average is {avg}")
else:
    print("No positive numbers entered")
     

    


