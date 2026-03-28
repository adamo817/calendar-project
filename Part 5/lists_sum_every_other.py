def sum_every_other(num):
    if not num:
        return None
    
    total = 0
    for i in range(0, len(num), 2):
        total += num[i]
    
    return total

def main():
    num = [1, 2, 3, 4, 5]
    result = sum_every_other(num)
    print(result)

if __name__ == "__main__":
    main()
