total_gigs = int(input("Number of gigs: "))
same_gigs = int(input("Gigs to be played with the same set of strings: "))
price = float(input("Price of a set of guitar strings: "))

if same_gigs > 0:
 gigs = total_gigs//same_gigs
 if total_gigs%same_gigs > 0:
  gigs += 1
else:
 gigs = 0

print()

print(f"The guitarist needs {gigs} new sets of guitar strings")
print(f"The total cost is {gigs * price:.2f} euros")


