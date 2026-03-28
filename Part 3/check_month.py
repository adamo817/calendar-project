while True:
    x = input("Enter a month number: ")
    try:
        x = int(x)  
        if (1 <= x <= 12):
            print("OK")
            break
        else: 
            print(f"{x} is not a valid month number")
            print()
    except ValueError: 
        print(f"'{x}' is not a valid month number")
        print()




 






   
   



     
     




   