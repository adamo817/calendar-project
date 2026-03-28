nums = []
for i in range(5):
    n = int(input("Enter an integer: "))
    nums.append(n)
    
print()
nums.sort(reverse = True)
print(*nums)