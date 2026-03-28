def common_members(list1, list2):
    for element in list1:
        if element in list2:
            return True
    return False

def main():
    list1 = [1,3,5]
    list2 = [5,7,9]
    result = common_members(list1, list2)
    print(result)

    list1 = [1,3,5]
    list2 = [6,7,9]
    result = common_members(list1, list2)
    print(result)

if __name__ == "__main__":
    main()
