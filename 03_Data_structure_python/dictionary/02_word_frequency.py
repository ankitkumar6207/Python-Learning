s = "python is good python is easy"

freq = {}

for word in s.split():
    freq[word] = freq.get(word,0)+1

print(freq)


# method 2 
s = "python is good python is easy"

freq = {}

for word in s.split():

    if word in freq:
        freq[word] += 1

    else:
        freq[word] = 1

print(freq)

