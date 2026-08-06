s = "banana"

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)

# method 2 
s = "banana"

freq = {}

for ch in s:

    if ch in freq:
        freq[ch] += 1

    else:
        freq[ch] = 1

print(freq)



