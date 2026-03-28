def count_successive_duplicates(nums):
    count = 0
    i = 0
    while i < len(nums)-1:
        if nums[i] == nums[i+1]:
            count += 1
        i+=1
    return count

def main():
    nums = [3, 1, 1, 2, 1, 2, 2, 2, 3]
    result = count_successive_duplicates(nums)
    print (result)

if __name__ == "__main__":
    main()