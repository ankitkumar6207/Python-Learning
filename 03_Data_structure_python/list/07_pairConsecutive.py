# Pair consecutive elements

lst = [1,2,3,4,5,6]

result = []

for i in range(0,len(lst),2):
    result.append((lst[i],lst[i+1]))

print(result)


# using zip 
lst = [1,2,3,4,5,6]

print(list(zip(lst[::2],lst[1::2])))