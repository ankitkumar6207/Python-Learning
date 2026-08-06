# What is map()?

# map() applies a function to every element of an iterable and returns a new iterable (map object).
# map(function, iterable)
#  it will return a map object which is an iterable and we can convert it to list or tuple or set.

# multiplying each elements 
numbers = [1,2,3,4,5]
result = list(map(lambda x: x*x, numbers))
print(result)


# convert to upper case 
names = ["ankit","rahul","amit"]
result = list(map(str.upper,names))
print(result)


# filter 
# filter() returns only those elements that satisfy a condition.
# syntax 
# filter(function, iterable)
# it will also return a filter object which is an iterable and we can convert it to list or tuple or set.


numbers=[1,2,3,4,5,6]
result=filter(lambda x:x%2==0,numbers)
print(list(result))


names=["Ankit","Rahul","Alexander"]
result=list(filter(lambda x:len(x)>5,names))
print(result)


# reduce 
# Unlike map() and filter(), reduce() is in the functools module.
from functools import reduce

# reduce() repeatedly combines elements into a single value.
# synxtax
reduce(function, iterable)

from functools import reduce
numbers=[1,2,3,4,5]
result=reduce(lambda x,y:x+y,numbers)
print(result) # 15


# multiplay each elements 
numbers=[1,2,3,4]
result=reduce(lambda x,y:x*y,numbers)
print(result)


# use cases 
# 1. map : perform any operation on each element 
# 2. filter : keep only those element which satisfy some condtion 
# 3. reduce : perform any operation and return a single value 



from functools import reduce
employees = [
 {"name": "Jyothi", "salary": 50000},
 {"name": "Muskan", "salary": 75000},
 {"name": "Manikanta", "salary": 40000},
 {"name": "Harshita", "salary": 90000}
]
hike_salary = list(map(lambda x: x["salary"] * 1.1, employees))
high_salary = list(filter(lambda x: x > 60000, hike_salary))
total_salary = reduce(lambda x, y: x + y, high_salary)
print("After Hike:", hike_salary)
print("Salary > 60000:", high_salary)
print("Total:", total_salary)








