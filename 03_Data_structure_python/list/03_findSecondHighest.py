# find second highest element without using sort 

lst = [10,4,20,15,8]

largest = second = float('-inf')
print(largest)

for num in lst:
    if num > largest:
        second = largest
        largest = num

    elif num > second and num != largest:
        second = num

print(second)

# method 2  using builtin 
lst = [10,4,20,15,8]

print(sorted(set(lst))[-2])

