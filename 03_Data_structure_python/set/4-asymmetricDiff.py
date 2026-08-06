# 4. Asymmetric Difference

list1 = [23,4,5,6]
list2 = [1,2,3,4,5]
print(set(list1)-set(list2))

result=[]

for i in list1:
    if i not in list2:
        result.append(i)

print(result)