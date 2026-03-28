total = 0
s = input("Enter a string: ")

for ch in s:
    if ch.isdigit():
        total += int(ch)

print()
print(f"The sum of digits is {total}")

