# 1. Find Union of Two Lists
list1 = [1,2,3,4]
list2 = [3,4,5,6]

result = set(list1) | set(list2)

print(result)

# or 
result = set(list1).union(set(list2))

# without set 
list1 = [1,2,3,4]
list2 = [3,4,5,6]

result = []

for i in list1:
    if i not in result:
        result.append(i)

for i in list2:
    if i not in result:
        result.append(i)

print(result)