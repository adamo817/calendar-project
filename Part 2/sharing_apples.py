apples = int(input("How many apples? "))
children = int(input("How many children? "))

each = apples//children
left = apples%children

print()

print(f"Each child will get {each} apples.")
print(f"There will be {left} leftover apples.")

