def count_distinct (num):
    return len(set(num))

def main():
    num = [1,2,2,1,3,3,2]
    print(count_distinct(num))

    num = [1,2,4,6,5,3,7]
    print(count_distinct(num))

if __name__ == "__main__":
    main()
