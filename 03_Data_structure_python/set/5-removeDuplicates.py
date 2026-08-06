# 5. Remove Duplicates

lst=[1,2,3,2,4,5,1]

print(list(dict.fromkeys(lst)))



# without set 
lst=[1,2,3,2,4,5,1]

result=[]

for i in lst:
    if i not in result:
        result.append(i)

print(result)