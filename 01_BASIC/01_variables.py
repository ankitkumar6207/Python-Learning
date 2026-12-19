# we can check id and type of any vaiable 
x = 23
print(id(x)) # location of the variable in memory
print(type(x))


nested_list = [[1, 2], [3, 4], [5, 6]]
list = []
for sublist in nested_list:
    list.extend(sublist)
print(list) # Output: [1, 2, 3, 4, 5, 6]
