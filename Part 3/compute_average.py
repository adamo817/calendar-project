total = 0
count = 0

x = float(input("Enter first number: "))

while x != 0:
    total += x
    count += 1
    x = float(input("Enter next number: "))


if count > 0:
    avg = total/count
    print(f"The average is {avg:.2f}")
else:
    print("Nothing to be calculated")
