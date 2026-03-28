female = int(input("Enter the number of female students: "))
male = int(input("Enter the number of male students: "))

total = female + male

if total == 0:
 femalePer = 0.0
 malePer = 0.0
else:
 femalePer = female/total * 100
 malePer = male/total * 100

print()

print(f"Female: {femalePer:.1f} %")
print(f"Male: {malePer:.1f} %")


      




             