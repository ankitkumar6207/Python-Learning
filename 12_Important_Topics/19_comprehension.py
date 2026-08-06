# A comprehension is a concise way to create a new collection (list, dictionary, set, or generator) from an iterable.


# instead of writing 
num = []
for i in range(1,11):
    num.append(i)
  
num.extend({1:'hello',2:'bye'})
print(num)

# you can write using comprehension 
numbers = [i for i in range(1,11)]
print(numbers)


# There are 4 types:
#     List Comprehension 
#     Dictionary Comprehension {}for key value pairs  
#     Set Comprehension  {} for single element 
#     Generator Comprehension

# tuple comprehension is not there , because () is used for generator 

# 1 list comprehension 
# 1. 
# [expression for loop condition] (condition only if , not else)
# expression : what to store

#2 using if else in comprehension
# when if else comes then it must be in expression section 
# 
lst = ["Even" if i%2==0 else "Odd" for i in range(5)] 
print(lst)

result = ["Pass" if marks>=40 else "Fail"
          for marks in [25,50,70,30]]

#3 nested list comprehension 
pairs = []
for i in [1,2]:
    for j in [3,4]:
        pairs.append((i,j))
print(pairs)

# comprehension 
pairs = [(i,j) for i in [1,2] for j in [3,4]]
print(pairs)


lst = [1,2,3,4,4,56,7,7,9]
# res = [(i,j) for i in lst for j in lst if i+j ==8]
res = [(i,j) for i in lst for j in lst if i % 2 ==0 and j%2!=0]
print(res)

# 2. Dictionary Comprehension

square = {i:i*i for i in range(1,6)}
print(square)

# with condition 
even = {i:i*i for i in range(10)
        if i%2==0}
print(even)

#from two list 
names = ["Ram","Shyam","Mohan"]
marks = [90,85,80]
result = {name:mark
          for name,mark in zip(names,marks)}
print(result)





# 3 set comprehension 
# remove duplicates automatically 
numbers = [1,2,2,3,3,4]
result = {i for i in numbers}
print(result)


#4 generator comorehension 
numbers = (i*i for i in range(5))
print(numbers) # <generator object ...>

for i in numbers:
    print(i)


# List	                   Generator
# []	                           ()
# Stores all values          Produces values one by one
# More memory	               Less memory
# Faster when you need all   Better for large data streams
# values immediately	




# remove empty strings
data = ["Python","","Java","","AI"]
result = [x for x in data if x]

# Try solving these without looking at the answers:
# Create a list of squares from 1–10.
# Create a list of even numbers from 1–50.
# Create a list of words longer than 4 characters.
# Convert all names to uppercase.
# Remove all negative numbers from a list.
# Create a dictionary mapping numbers to their cubes.
# Create a dictionary from two lists using zip().
# Remove duplicates from a list using a set comprehension.
# Create a generator that yields squares from 1–100.
# Replace even numbers with "Even" and odd numbers with "Odd" using a single comprehension.

# method 1 
numbers = list(range(1,11))
result = {numbers[i+1]: numbers[i]
          for i in range(0, len(numbers)-1, 2)}
print(result)


#method 2 
lst = [i for i in range(1,11)]
odd = lst[::2]
even = lst[1::2]
print(even)
print(odd)



result = {
    i: ("Even" if i%2==0 else "Odd") # if else for value only
    for i in range(1,5)
}
print(result)


names=["A","B","C"]

marks=[90,80,70]

{name:mark
 for name,mark in zip(names,marks)}


# for swapping the value from key to value 

student={
"A":90,
"B":80,
"C":70
}
result={v:k
        for k,v in student.items()}


# converting list of values into dictionary
words=["apple","banana","cat"]

result={word:len(word)
        for word in words}


# five pattern to work on 
# 1 Number → Square
{i: i*i for i in range(5)}

# 2.Two lists → Dictionary
{k: v for k, v in zip(keys, values)}

# 3 Filter with if
{i: i*i for i in range(10) if i % 2 == 0}

# 4. Swap keys and values
{v: k for k, v in d.items()}

# 5. Transform values with if-else
{i: ("Even" if i % 2 == 0 else "Odd") for i in range(1, 6)}










