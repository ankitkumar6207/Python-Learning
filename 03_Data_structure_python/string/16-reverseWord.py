# Reverse Each Word Without Changing Their Position
s = "Python is awesome"

result = []

for word in s.split():
    result.append(word[::-1])

print(" ".join(result))


