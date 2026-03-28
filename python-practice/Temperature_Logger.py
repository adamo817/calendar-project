temps = []
temp = int(input("Enter temperature (-1 ends): "))
while temp != -1:
    temps.append(temp)
    temp = int(input("Enter temperature (-1 ends): "))

temps.sort()
for i in temps:
    print(i)



