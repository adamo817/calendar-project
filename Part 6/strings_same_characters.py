first = input("Enter first string: ")
second = input("Enter second string: ")

first = first.replace(" ", "")
second = second.replace(" ", "")

if sorted(first) == sorted(second):
    print("Same characters")
else: 
    print("Different characters")