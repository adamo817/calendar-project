def power(base, exponent): 
    return base**exponent

def main(): 
    x = float(input("Enter a base value: ")) 
    y = float(input("Enter a exponent value: ")) 
    result = power(x, y)
    print (result)

main()