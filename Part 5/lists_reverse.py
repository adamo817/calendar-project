nums = []
num = int(input("How many integers? "))
for i in range(num):
    n = int(input("Enter an integer: "))
    nums.append(n)
print()
nums.reverse()
print (*nums)


