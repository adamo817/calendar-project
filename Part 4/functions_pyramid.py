def print_pyramid(height):
    for i in range(1, height + 1):
        spaces = " " * (height - i)
        stars = ((i * 2 - 1) * "*")
        print (spaces + stars)

def main ():
    x = int(input("Enter pyramid height: "))
    print_pyramid(x)
    

if __name__ == "__main__":
    main()


