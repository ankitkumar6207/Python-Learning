# Types of Decorator 

# 1. Function decorator 
def logger(func):
    def wrapper():
        print("Start")
        func()
        print("End")
    return wrapper
@logger
def hello():
    print("Hello")
hello()

#2 Class decorator 
class Logger:
    def __init__(self, func):
        self.func = func

    def __call__(self):
        print("Before")
        self.func()
        print("After")

@Logger
def hello():
    print("Hello")
hello()


#3 Method Decorator 
# used inside class 
class Student:
    @staticmethod
    def hello():
        print("Hello")


#4 decorator with arguments 
def repeat(times):
    def decorator(func):
        def wrapper():
            for i in range(times):
                func()
        return wrapper
    return decorator
@repeat(3)
def hello():
    print("Python")
hello()




#5 buitin decorator 
# @property
# @staticmethod
# @classmethod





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

