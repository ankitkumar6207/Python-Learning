# 9. Check if Two Lists Have Any Common Element
a=[1,2,3]
b=[5,6,2]

True 

print(bool(set(a)&set(b)))

# without builtin method 
flag=False

for i in a:
    if i in b:
        flag=True
        break

print(flag)


