from urllib.request import urlopen
url = "https://www.mit.edu/~ecprice/wordlist.10000"
word_list = urlopen(url).read().splitlines()
words = []
for line in word_list:
    words.append(line.decode("utf-8"))
total_words = len(words)
total_char = 0
for word in words:
    total_char += len(word)
avg = total_char/ total_words
counters = [0] * 23
for word in words:
    counters[len(word)] += 1
print(f"{total_words} words")
print(f"The average word length is {avg}")
print("Length Count")
for length in range(1, 23):
    print(f"{length:>6} {counters[length]:>5}")



