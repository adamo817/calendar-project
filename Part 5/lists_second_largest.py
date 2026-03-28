def second_largest (num):
   distinct = list(set(num))
   distinct.sort()
   if len(distinct) <= 1:
       return None

   return distinct[-2]
def main():
    num = [1,3,5,7]
    result = second_largest(num)
    print (result)

    num = [5,5,5]
    result = second_largest(num)
    print (result)

    num = [1,1,2,2]
    result = second_largest(num)
    print (result)

if __name__ == "__main__":
    main()
