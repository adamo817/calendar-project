words = []
x = input("Enter a word (quit ends): ")
while x != "quit":
    words.append(x)
    x = input("Enter a word (quit ends): ")

words.sort()
for i in words:
    print (i)


    



