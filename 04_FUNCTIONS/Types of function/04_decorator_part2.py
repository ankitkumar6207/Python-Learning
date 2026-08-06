# 1. Simple Function Decorator (No Arguments)
# A decorator that accepts a function and returns a wrapper. 
def new_decorator(original_func):   
    def wrapper():
        print("some extra code, before the original function,yet to be renovated")
        original_func()
        print("some extra code, after the original function & its renovated")
    return wrapper  

@new_decorator	#this adds functionality of new_decorator(original func),if v dont want v can just comment this
def func_needs_decorator():
	print("i want to be decorated:!")
	print("yes i finished my work")
     
func_needs_decorator()


# 2. Decorator for Functions with Arguments
# The wrapped function accepts arguments using *args and **kwargs.
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function")
        func(*args, **kwargs)
        print("After function")
    return wrapper
@my_decorator
def add(a, b):
    print(a + b)

add(10, 20)

# output 
# Before function
# 30
# After function



# 3. Decorator that Returns a Value
# If the decorated function returns something, the wrapper should return it too.

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Calculating...")
        result = func(*args, **kwargs)
        return result
    return wrapper
@my_decorator
def multiply(a, b):
    return a * b

print(multiply(5, 6))

# Output
# Calculating...
# 30

#4. Decorator with Arguments (Parameterized Decorator)
# The decorator itself accepts arguments.
# it is also called decorator factory 

def repeat(n):
    def decorator(func):
        def wrapper():
            for _ in range(n):
                func()
        return wrapper
    return decorator


@repeat(3)
def hello():
    print("Hello")

hello() # it will print Hello thrice

# Decorator Arguments
#         ↓
# Decorator
#         ↓
# Wrapper
#         ↓
# Function

# 5. Class Decorator
# A class can also act as a decorator by implementing __call__().
class MyDecorator:
    def __init__(self, func):
        self.func = func

    def __call__(self):
        print("Before")
        self.func()
        print("After")

@MyDecorator
def greet():
    print("Hello")
greet()


#Before 
#Hello 
#After



# 6. Decorating a Class
# A decorator can modify a class instead of a function.

def add_method(cls):
    def display(self):
        print("New method added!")

    cls.display = display
    return cls


@add_method
class Student:
    pass


s = Student()
s.display()

# New method added!

# 7. Multiple (Stacked) Decorators
# Decorators are applied from top to bottom.

def decorator1(func):
    def wrapper():
        print("Decorator 1")
        func()
        print("after decorator 1")
    return wrapper
def decorator2(func):
    def wrapper():
        print("Decorator 2")
        func()
        print("after decorator 2")
    return wrapper
@decorator1
@decorator2
def hello():
    print("Hello")
hello()

# equivalent to:  hello = decorator1(decorator2(hello))

# 8. builtin decorators
from abc import ABC, abstractmethod  
@staticmethod
@classmethod 
@abstractmethod 

@property

class Student:
    def __init__(self):
        self._marks = 90
        
    @property
    def marks(self):
        return self._marks


s = Student()
print(s.marks)
# Notice you access marks like an attribute instead of calling marks().



# 9. functools.wraps 
# without this we looses meta data about the code 

# @wraps copies that metadata from the original function to the wrapper and also sets the __wrapped__ attribute, making debugging, introspection, and documentation work correctly.


# Rule to remember: Whenever you write a custom decorator, it's considered best practice to use @functools.wraps unless you have a specific reason not to.

# why do we use this 
def my_decorator(func):

    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def greet():
    """This function greets the user.""" #this is doc 
    print("Hello")


print(greet.__name__) #should give greet but -> wrapper
print(greet.__doc__) #should give comment but -> None

# because when we execute greet who is having decorator it becomes 
# greet = my_decorator(greet)
# The original greet() function is hidden inside the wrapper.
# The variable greet now points to wrapper, not the original function.

# solution : functools.wraps

from functools import wraps
def my_decorator(func):
    @wraps(func)
    def wrapper():
        print("Before")
        func()
    return wrapper
@my_decorator
def greet():
    """Greeting Function"""
    print("Hello")


print(greet.__name__) #greet
print(greet.__doc__) #Greeting Function




