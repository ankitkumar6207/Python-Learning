# 8. Longest Word in a Sentence

s = "Python is an amazing programming language"
print(max(s.split(), key=len))

# without builtin 
words = s.split()
longest = words[0]
for word in words:

    if len(word) > len(longest):
        longest = word

print(longest)