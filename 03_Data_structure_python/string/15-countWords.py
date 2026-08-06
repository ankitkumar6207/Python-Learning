# 15. Count Words in a Sentence

s = "Python is awesome"

print(len(s.split()))


# method 2
s = "Python is awesome"

count = 1

for ch in s:

    if ch == " ":
        count += 1

print(count)