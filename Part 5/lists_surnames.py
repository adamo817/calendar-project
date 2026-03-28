surnames = []
surname = input("Enter a surname (ok ends): ")
while surname != "ok":
    surnames.append(surname)
    surname = input("Enter a surname (ok ends): ")
  
print()
surnames = sorted(set(surnames))
print(*surnames, sep = ", ")

