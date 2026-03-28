count = 0
x = input("Enter first string: ")

if x != "quit":
    while x != "quit":
        if x.lower() == "pearl":
            count += 1
        x = input("Enter next string: ")
    print()
    print(f"{count} pearls")

print("Bye!")

