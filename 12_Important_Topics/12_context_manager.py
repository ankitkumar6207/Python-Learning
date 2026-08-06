# A Context Manager is an object that automatically manages resources.

# It performs two things:
#     Setup (before the block starts)
#     Cleanup (after the block ends)

# Even if an exception occurs, cleanup still happens.

# keyword used in context manager : with , as 

# without context manager we need to close the file everytime and if some exception occurs while executing
# the code without closing then thaat file never be closed and memory leak will be there 



# with open(...)
# with threading.Lock()
# with sqlite3.connect(...)

# all three are context managers 




# Why use a Context Manager?
#     Automatically releases resources.
#     Prevents memory leaks.
#     Makes code cleaner.
#     Handles exceptions safely.


# A context manager internally provides the same guarantee as try...finally, but with cleaner and more reusable code.

# A context manager is an object that automatically manages resources by performing setup before a block of code executes and cleanup afterward, even if an exception occurs. 
# In Python, context managers are used with the with statement and are implemented either by defining __enter__() and __exit__() methods or by using the @contextmanager decorator with yield.



with open("data.txt", "r") as file:
    print(file.read())


# what heppens internally 
# with something as obj:
# it automatically calls 

# __enter__()
# ↓
# Your Code
# ↓
# __exit__()

# The Magic Methods
# Every context manager has two methods.

# __enter__(): Runs before the block starts. (setup)
# __exit__() : Runs after the block finishes.(clenup)


class MyContext:
    def __enter__(self):
        print("Resource Opened")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Resource Closed")
with MyContext():
    print("Working...")

# even though if any excetion occur the __exit__ will run 

# def __exit__(self, exc_type, exc_value, traceback):
# These parameters tell you about any exception that occurred inside the with block.


class MyContext:

    def __enter__(self):
        print("Start")
        return self

    def __exit__(self, exc_value, exc_type, traceback):
        print(exc_type)
        print(exc_value)


with MyContext():
    print(10/0)

# output : 
# Start
# <class 'ZeroDivisionError'>
# division by zero


# THere are 2 types of contex manager in python 

# Type 1: Class-Based Context Manager
# __enter__() and __end()__ will be used 

class FileManager:

    def __enter__(self):
        print("Open File")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Close File")


with FileManager():

    print("Reading File")


# 2  Generator based context manager 
# uses 
# contextlib.contextmanager


from contextlib import contextmanager

@contextmanager
def my_context():
    print("Opened")
    yield
    print("Closed")
with my_context():
    print("Working")



# real time example 
import time
from contextlib import contextmanager

@contextmanager
def timer():
    start = time.time()
    yield
    end = time.time()
    print("Execution Time:", end-start)
with timer():
    time.sleep(2)




class cont:
    def __enter__(self):
        print("starting")
        return self 
    def __exit__(self,exc_type,exc_value,traceback):
        print(exc_type)
        print(exc_value)

with cont():
    print(10/0)


from contextlib import contextmanager 

@contextmanager
def manager():
    print("start")
    yield
    print("done")

with manager():
    print(10/00)
    


