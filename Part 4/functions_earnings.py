def compute_earnings(hourly_wage, hours_worked):
    if hours_worked <= 40:
        return (hourly_wage* hours_worked)
    else:
        normal = hourly_wage * 40
        overtime = (hours_worked - 40)*(hourly_wage * 1.5)
        return (normal + overtime)

def main():
    wage = float(input("Enter wage: "))
    hours = int(input("Enter hours: "))
    earnings = compute_earnings(wage, hours)
    print(f"The earnings are {earnings:.2f}")

main()
