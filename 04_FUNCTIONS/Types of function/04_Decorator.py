# decorators is used to define a function that takes another function as an argument and extends its behavior without explicitly modifying it. It allows you to add functionality to existing functions in a clean and reusable way.

# using @ as decorator, if not commented it means the funciton is on & if commented it is off
#main purpose for decorator is utilize to already existing function w/t writing from scratch.

# decorator is atype of higher order function 



# decorator chaining 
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



# Timing decorator 
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution Time: {end-start:.4f}")
        return result
    return wrapper
@timer
def square():
    total = 0
    for i in range(1000000):
        total += i*i
    return total
square()


#property with decorator 
class Circle:
    def __init__(self, radius):
        self.radius = radius
    @property
    def area(self):
        return 3.14 * self.radius * self.radius
c = Circle(5)
print(c.area)



import time 
def decorator(func):
    def wrapper(*args,**kwargs):
        print("before calculation")
        start = time.time()
        print(start)
        res = func(*args,**kwargs)
        end = time.time()
        print(end)
        print(f"after calculation time is {end - start:.2f}")
        return res 
    return wrapper 

@decorator
def calculate():
    total = 0 
    for i in range(10000000):
        total+= i * 2
    print(total)
    return total 
calculate()





