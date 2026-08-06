# python memory management 

# Mutable → The object can be changed after it is created.
# Immutable → The object cannot be changed after it is created.

# Immutable objects 
# int float bool str tuple frozenset bytes
x = 10
print(id(x))

x = 20
print(id(x))

# both the address will be different , it will not change the actual value instead it 
# will creata a new object 

# Keys must be immutable because dictionaries use hashing. If a key changed after insertion, Python would no longer know where to find it efficiently.

name = "Python"
name[0] = "J" ## error , string cannot be modified 

# Mutable Objects
# Common mutable types:

# list
# dict
# set

# Most user-defined class instances

# 1>> Python automatically manages memory using the Python Memory Manager.

# unlike c and c++ we dont need to allocate or free the memory 

# memory manager 
    #    Python Program

    #             │
    #             ▼

    #    Python Memory Manager

    #   ┌────────────────────┐
    #   │ Allocate Memory    │
    #   │ Free Memory        │
    #   │ Garbage Collection │
    #   │ Memory Pools       │
    #   └────────────────────┘

    #             │
    #             ▼

    #        Computer RAM


a = 10


# Creates an integer object.
# Allocates memory.
# Stores the value.
# Makes a point to it.


#2 >>  python mainly has two memory area : stack and heap 
# object mainly leaves in heap memory 
# and function calls and local reference stays in stack memory 

x = [1,2,3,4]

# x is stored in stack variable 
# [1,2,3,4] stored in heap memory 

# and x is referencing to the object 


# reference : everything in python is an object 
a = [1,2,3,4]
b = a 
# here a and b both are pointing to same object in heap memory 

#3 >> Reference Count : python keeps track of How many references point to an object.


# Reference Count = 2 #for above example 

del a
# reference count = 1
del b 
# reference count = 0



import sys
a = [1,2,3]
print(sys.getrefcount(a))

# it might give 2 
# Another temporary reference is passed to getrefcount().



# 4 >> Garbage collection 
# What happens when reference count becomes zero?
# The object is deleted immediately.

a = [1,2]
del a

# No references remain. Memory is freed.


# Why Garbage Collector?
# 5 >> Reference counting has one problem : circular reference 

class A:
    pass
obj1 = A()
obj2 = A()
obj1.ref = obj2
obj2.ref = obj1

del obj1
del obj2

# They still reference each other. Reference count never reaches zero.
# Without a garbage collector, this would be a memory leak.


# Python's Garbage Collector detects this situation and removes the objects.

# 6 >> gc Module 
import gc
print(gc.get_count())

# Shows the garbage collection counters.








