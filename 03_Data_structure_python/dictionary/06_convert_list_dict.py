# 7. Convert Two Lists into Dictionary

keys=['A','B','C']

values=[1,2,3]

print(dict(zip(keys,values)))


# method 2 
result={}

for i in range(len(keys)):
    result[keys[i]]=values[i]

print(result)