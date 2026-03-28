


def main ():
    nums = []
    for i in range(5):
        num = int(input("Enter an integer: "))
        nums.append(num)
    
    distinct = sorted(set(nums))
    all_sorted = sorted(nums)
    print(*distinct, sep = ", ")
    print(*all_sorted, sep = ", ")

if __name__ == "__main__":
    main()
    
      






    





    









