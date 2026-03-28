from datetime import date
from calendar import monthrange

def print_month_calendar(year, month):
    my_date = date(year, month, 1)
    

    first_weekday = my_date.weekday() + 1
    

    days_in_month = monthrange(year, month) [1]

    print()

    month_names = ["", "January", "February", "March", "April", "May","June",
 "July", "August", "September", "October", "November", "December"]
    
    print(f" > {month_names[month]} {year} <")
    print(f"{'Mon':>4}{'Tue':>4}{'Wed':>4}{'Thu':>4}{'Fri':>4}{'Sat':>4}{'Sun':>4}")


    empty_slots = first_weekday - 1
    print("    " * empty_slots, end="")
    
    for day in range(1, days_in_month + 1):
        print(f"{day:4d}", end="")
        position = first_weekday + day - 1
        if position % 7 == 0:
            print()

    last_position = first_weekday + days_in_month - 1
    if last_position % 7 != 0:
        print()
    
def main():
        x = int(input("Enter year: "))
        y = int(input("Enter month: "))
        print_month_calendar(x, y)


if __name__ == "__main__":
        main()





  



