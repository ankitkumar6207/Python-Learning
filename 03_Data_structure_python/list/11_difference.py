# symmetric and asymmetric difference 

# 1. Symmetric Difference

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

[1, 2, 3, 6, 7, 8]

# These are the elements that are present in either list but not in both.

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

result = list(set(list1) ^ set(list2))

print(result)

# without using set 
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

result = []

for i in list1:
    if i not in list2:
        result.append(i)

for i in list2:
    if i not in list1:
        result.append(i)

print(result)


# 2. Asymmetric Difference (Difference)

list1 = [1,2,3,4,5]
list2 = [4,5,6,7,8]
[1,2,3]

# method 1 
list1 = [1,2,3,4,5]
list2 = [4,5,6,7,8]

result = list(set(list1) - set(list2))
print(result)

# method 2 
list1 = [1,2,3,4,5]
list2 = [4,5,6,7,8]

result = []

for i in list1:
    if i not in list2:
        result.append(i)

print(result)

