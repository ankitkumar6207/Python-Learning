t=((1,2),(3,4),(5,6))

result=[]

for i in t:
    for j in i:
        result.append(j)

print(tuple(result))