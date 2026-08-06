# 2. Check Anagram
s1 = "listen"
s2 = "silent"
# the frequency of each character and length of both the string must be same 
True

print(sorted(s1) == sorted(s2))

# without sorting 
s1 = "listen"
s2 = "silent"

if len(s1) != len(s2):
    print(False)
else:
    freq = {}
    for ch in s1:
        freq[ch] = freq.get(ch,0)+1
    for ch in s2:
        if ch not in freq:
            print(False)
            break

        freq[ch] -= 1

    print(all(v == 0 for v in freq.values()))