# enumerate() adds an index (counter) to an iterable (list, tuple, string, etc.).

# without enumerator 
fruits = ["Apple", "Banana", "Mango"]
index = 0
for fruit in fruits:
    print(index, fruit)
    index += 1


# using enumerator 
fruits = ["Apple", "Banana", "Mango"]
for index, fruit in enumerate(fruits):
    print(index, fruit)

# start from another number 
fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)


# real world example 
menu = ["Pizza", "Burger", "Pasta"]

for number, item in enumerate(menu, start=1):
    print(f"{number}. {item}")






## eval()
# eval() evaluates a string as a Python expression and returns the result.

# syntax : eval(expression)

# ex :
# x = "10 + 20"
# print(eval(x)) #output : 30

#calculator 
expression = input("Enter expression: ")
print(eval(expression))

# inut : 25+15*2
# output : 55

# we can take list as an input using eval()
ls = eval(input())
print(ls)

# it is not safe because while taking input , the user can give any data ,
# and it will execute that it it gives any cpu queries then it can hack it 
# so for simple query use ast.literal_eval()


### zip()
# zip() combines multiple iterables element by element.
# syntax : zip(iterable1,iterable2,..)

names = ["Ankit", "Rahul", "Aman"]
marks = [90, 80, 85]
hel = list(zip(names,marks))
print(hel)
for name, mark in zip(names, marks):
    print(name, mark)


names = ["Ankit", "Rahul", "Aman"]
marks = [90, 80, 85]
cities = ["Ranchi", "Delhi", "Mumbai"]
for name, mark, city in zip(names, marks, cities):
    print(name, mark, city)

#different length iterable zip
a = [1, 2, 3]
b = ['A', 'B']

print(list(zip(a, b)))
print(dict(zip(a,b)))


#unzipping 
students = [
    ("Ankit", 90),
    ("Rahul", 80),
    ("Aman", 85)
]

names, marks = zip(*students)

print(names)
print(marks)
# The * operator unpacks the list of tuples before passing it to zip().

# zip stops merging at its gets the smallest iterable
 


# zip_longest() (Continues until longest list)

from itertools import zip_longest

names = ["Ankit", "Rahul", "Aman"]
marks = [90, 80]

for item in zip_longest(names, marks):
    print(item)

('Ankit', 90)
('Rahul', 80)
('Aman', None)
# the missing value is filled with null 


# filling values with our own value 
from itertools import zip_longest
names = ["Ankit", "Rahul", "Aman"]
marks = [90, 80]

for item in zip_longest(names, marks, fillvalue="Not Available"):
    print(item)



from itertools import zip_longest
ank = [12,3,4,1]
b = (1,2,3)
print(list(zip_longest(ank,b,fillvalue ="Not available")))

