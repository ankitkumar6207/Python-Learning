# 6. Check Subset
A={1,2}
B={1,2,3,4}

print(A.issubset(B))

# without builtin 
flag=True

for i in A:
    if i not in B:
        flag=False
        break

print(flag)


# check superset 
print(B.issuperset(A))

# without builtin 
flag=True

for i in A:
    if i not in B:
        flag=False
        break

print(flag)