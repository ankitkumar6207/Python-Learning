# A lambda and anonymouse function are same 

#syntax of lambda function 
# lambda arguments: expression

#when we want to perfome function in one line then we use lambda function 

def add(a, b):
    return a + b

#using lambda function we can write this function in one line
add = lambda a,b: a + b
print(add(2,3)) 

print((lambda a,b: a + b)(2,3)) # we can call lambda function without assigning it to any variable


# Why do we use Lambda?
# We use lambda when we need a small function only once.
# Instead of writing a full function.


students = [
    ("Ankit", 85),
    ("Rahul", 70),
    ("Amit", 95)
]
students.sort(key=lambda student: student[1])
print(students)

# Limitation

# A lambda function can contain only one expression.


# lambda x:
#     print(x)
#     return x
# If your logic needs multiple statements, loops, or conditions that span multiple lines, use a normal function with def.

# A lambda function is an anonymous, single-expression function in Python created using the lambda keyword. It is commonly used for short, temporary operations, especially with functions like map(), filter(), sorted(), and reduce().





