# Remove duplicates while preserving the original order
# method 1 

lst = [1, 2, 3, 2, 4, 5, 1, 6]

result = []

for i in lst:
    if i not in result:
        result.append(i)

print(result)


# method 2 using dict.fromkeys 
lst = [1, 2, 3, 2, 4, 5, 1, 6]

result = list(dict.fromkeys(lst))

print(result)