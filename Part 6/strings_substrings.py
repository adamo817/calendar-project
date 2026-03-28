x = input("Enter a string: ")
y = input("Enter a character: ")
for i in range(len(x) - 3):
    if x[i] == y:
        print(x[i : i+4])