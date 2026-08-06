# 3. Symmetric Difference 
list1 = [1,2,3,4]
list2 = [3,4,5,6]

print(set(list1) ^ set(list2))

result = []

for i in list1:
    if i not in list2:
        result.append(i)

for i in list2:
    if i not in list1:
        result.append(i)

print(result)