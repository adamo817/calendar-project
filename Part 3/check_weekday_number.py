try:
    x = int(input("Enter a weekday number: "))
    if 1 <= x <= 7:
        print ("OK")
    else:
        print("Please enter an integer between 1 and 7")
except ValueError:
    print("Please enter an integer between 1 and 7")

    


