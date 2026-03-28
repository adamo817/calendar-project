total = 0
count = 0

x = int(input("Enter first number: "))

while (x != 0):
    if (x > 0 and x%2 == 0):
        total += x
        count += 1
    x = int(input("Enter next number: "))

if (count > 0):
    avg = total / count
    print(f"Average is {avg}")
else:
    print("No valid numbers entered")
