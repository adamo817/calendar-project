included = True
first = input("Enter first string: ")
second = input("Enter second string: ")

if second == "":
    print("Nothing to be checked")
else:
    for i in second:
        if i not in first:
            included = False
    if included:
        print("Subset")
    else: 
        print("Not subset")



