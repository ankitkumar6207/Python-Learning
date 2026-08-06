# flatten a nested list 

 # [[1,2],[3,4],[5,6]]


lst = [[1,2],[3,4],[5,6]]

result = []

for i in lst:
    for j in i:
        result.append(j)

print(result)

#using extend 
lst = [[1,2],[3,4],[5,6]]

result = []

for i in lst:
    result.extend(i)

print(result)