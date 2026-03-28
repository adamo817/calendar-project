def add (float1, float2):
    total = float1 + float2 + 0.5
    convert = int(total)
    return (convert)


def main ():
    x = float(input("Enter a float: "))
    y = float(input("Enter a float: "))
    result = add(x, y)
    print (result)

if __name__ == "__main__":    
    main()