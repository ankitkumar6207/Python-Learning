# 14. Remove Special Characters
s = "Hello@123!!"

result = ""

for ch in s:

    if ch.isalnum():
        result += ch

print(result)

