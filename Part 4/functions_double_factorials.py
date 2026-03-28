def double_factorial(integer):
    start = 1
    for i in range(integer, 0, -2):
        start *= i
    return start

def main():
    for number in range(0, 10):
        result = double_factorial(number)
        print (f"{number}!! = {result}")

if __name__ == "__main__":
    main()