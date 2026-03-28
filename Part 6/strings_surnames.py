surnames = []
amount = int(input("How many surnames? "))
for i in range(amount):
    surname = input("Enter a surname: ")
    surname = surname.capitalize()
    surnames.append(surname)

answer = sorted(set(surnames))

print()
print(*answer)
