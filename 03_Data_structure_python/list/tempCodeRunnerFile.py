
lst = [1,0,2,0,5,3,0]
result = []
count = 0

for i in lst:
    if i != 0:
        result.append(i)
    else:
        count += 1
result.append([0]*count)

print(result)