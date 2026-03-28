x = input("Enter a string: ")
if len(set(x)) == len(x):
    print("No duplicates")
else: 
    print("Contains duplicate(s)")