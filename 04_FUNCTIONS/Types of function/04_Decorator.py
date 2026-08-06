# decorators is used to define a function that takes another function as an argument and extends its behavior without explicitly modifying it. It allows you to add functionality to existing functions in a clean and reusable way.

# using @ as decorator, if not commented it means the funciton is on & if commented it is off
#main purpose for decorator is utilize to already existing function w/t writing from scratch.

# decorator is atype of higher order function 


'''
In Python, when multiple decorators are applied to a single function, the sequence of application and execution follows a specific, consistent order: 

they are applied from bottom to top (closest to the function) during definition, and executed from top to bottom (outermost to innermost) when the function is called.

1. Application/Evaluation Order (Bottom-Up)
2. Execution Order (Top-Down)
3.Returning is again Bottom-up
'''


def A(func):
    def wrapper():
        print("A Before")
        func()
        print("A After")
    return wrapper

def B(func):
    def wrapper():
        print("B Before")
        func()
        print("B After")
    return wrapper

def C(func):
    def wrapper():
        print("C Before")
        func()
        print("C After")
    return wrapper


@A
@B
@C
def hello():
    print("Hello")

hello()
# outut 
# A Before
# B Before
# C Before
# Hello
# C After
# B After
# A After

# Remember this one sentence
# While creating decorators: Bottom → Up (C → B → A)
# While entering (calling the function): Top → Down (A → B → C)
# While returning back: Bottom → Up (C → B → A)



# 2. decorator with arguments 
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function")
        result = func(*args, **kwargs)
        print("After function")
        return result
    return wrapper


@my_decorator
def add(a, b):
    return a+b 
print(add(3,4))


@my_decorator
def introduce(name, age, city):
    print(f"My name is {name}, I am {age} years old and I live in {city}")


add(10, 20)


introduce("Ankit", 23, "Bangalore")



