# 10. Highest Occurring Character 

s = "banana"

freq = {}

for ch in s:
    freq[ch] = freq.get(ch,0)+1

print(max(freq,key=freq.get))

