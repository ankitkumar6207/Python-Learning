# 2. Find Intersection

list1 = [1,2,3,4]
list2 = [3,4,5,6]

{3,4}

print(set(list1) & set(list2))
# or 
print(set(list1).intersection(set(list2)))

# without set 
result = []

for i in list1:
    if i in list2:
        result.append(i)

print(result)