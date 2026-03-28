def rectangle_area(width, height):
    return width * height

def main():
    width = float(input("Enter a width: "))
    height = float(input("Enter a height: "))
    result = rectangle_area(width, height)
    print(result)

main()