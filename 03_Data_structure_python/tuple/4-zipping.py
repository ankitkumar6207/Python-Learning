# pair two tuple 
t1=(1,2,3)
t2=('A','B','C')

print(tuple(zip(t1,t2)))

# without zip 
t1=(1,2,3)
t2=('A','B','C')
result=[]

for i in range(len(t1)):
    result.append((t1[i],t2[i]))

print(tuple(result))