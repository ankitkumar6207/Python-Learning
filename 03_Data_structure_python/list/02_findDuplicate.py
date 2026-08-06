# Find duplicate elements

lst = [1,2,3,4,2,5,6,1,3]

duplicate = []
visited = []

for i in lst:
    if i not in visited:
        visited.append(i)
    elif i not in duplicate:
        duplicate.append(i)

print(duplicate)


# method 2 
# using set 
lst = [1,2,3,4,2,5,6,1,3]

seen = set()
duplicate = set()
for i in lst:
    if i in seen:
        duplicate.add(i)
    else:
        seen.add(i)

print(list(duplicate))