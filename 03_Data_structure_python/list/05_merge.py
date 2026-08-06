# Merge two sorted lists without using sort()

a = [1,3,5,7]

b = [2,4,6,8]
# [1,2,3,4,5,6,7,8] output 

i = j = 0
result = []

while i < len(a) and j < len(b):

    if a[i] < b[j]:
        result.append(a[i])
        i += 1

    else:
        result.append(b[j])
        j += 1

while i < len(a):
    result.append(a[i])
    i += 1

while j < len(b):
    result.append(b[j])
    j += 1

print(result)

# method 2 using sorted 
print(sorted(a+b))