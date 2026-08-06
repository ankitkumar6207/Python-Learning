# 6. Remove Duplicate Characters
s = "programming"
result = ""
for ch in s:
    if ch not in result:
        result += ch

print(result)


# using dictionary 
print("".join(dict.fromkeys(s)))

