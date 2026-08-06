# 3. Character Frequency

# banana
# {'b':1,'a':3,'n':2}

s = "banana"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch,0)+1
print(freq)


# method 2 
s = "banana"
for ch in set(s):
    print(ch, s.count(ch))