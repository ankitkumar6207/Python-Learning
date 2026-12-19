# Difference between sort() and sorted()
# sort()	                      sorted()
# Method of a list	        Built-in Python function
# Changes the original list	Does not change the original data
# Returns None	            Returns a new sorted object
# Works only on lists       	Works on lists, tuples, sets, strings, dictionaries, etc.



# sort()  : it will change the actual list and return None.
numbers = [5, 2, 8, 1]

numbers.sort()

print(numbers) # Output: [1, 2, 5, 8]

# sorted() : it will not change the actual list and return a new sorted object.
numbers = [5, 2, 8, 1]  
sorted_numbers = sorted(numbers)
print(sorted_numbers) # Output: [1, 2, 5, 8]
print(numbers) # Output: [5, 2, 8, 1]

# sorted will always return a list but sort will return None because it will change the original list.

t = (5, 2, 8, 1)
print(sorted(t)) #[1, 2, 5, 8]


name = "python"
print(sorted(name)) # ['h', 'n', 'o', 'p', 't', 'y']


student = {
    "c": 3,
    "a": 1,
    "b": 2
}

print(sorted(student))
#['a', 'b', 'c']

# By default, sorted() sorts the keys

numbers.sort(reverse=True)
sorted(numbers, reverse=True)

students = [
    ("Ankit", 85),
    ("Rahul", 70),
    ("Amit", 95)
]

result = sorted(students, key=lambda x: x[1])
print(result)

students.sort(key=lambda x: x[1])
print(students)



# Use sort() : when you want to permanently sort a list.
# Use sorted(): when you want to keep the original data unchanged or when you're sorting an iterable other than a list.