# 8. Find Common Elements Among Three Lists
a=[1,2,3,4]
b=[2,3,5]
c=[2,3,7]

{2,3}

print(set(a)&set(b)&set(c))

# without set 
result=[]

for i in a:
    if i in b and i in c:
        result.append(i)

print(result)