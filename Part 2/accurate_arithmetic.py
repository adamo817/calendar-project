from decimal import Decimal

first_text = input("Enter first number: ")
first_number = Decimal(first_text)

second_text = input("Enter second number: ")
second_number = Decimal(second_text)

print()
print( f"{first_number} + {second_number} = " 
f"{first_number + second_number}"
)