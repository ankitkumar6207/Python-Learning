# rotate by k position 
lst = [1,2,3,4,5]
k = 2

[4,5,1,2,3]
lst = [1,2,3,4,5]
k = 2
k = k % len(lst)
result = lst[-k:] + lst[:-k]
print(result)

# without slicing 
lst = [1,2,3,4,5]
k = 3
for _ in range(k):
    last = lst.pop()
    lst.insert(0,last)

print(lst)


