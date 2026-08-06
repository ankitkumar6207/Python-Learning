# dunder method , we can overwrite it and use it to work with objects

class A:
    def __init__(self,name):
        self.name = name 

    def __str__(self):
        return "usng str dunder method"
        
    def __add__(self,other):
        return self.name + other.name
        
    def __gt__(self,other):
        print(self.name)
        print(other.name)
        return len(self.name) > len(other.name)
        
obj = A("Ankits")
obj2 = A("Kumar")
print(obj)
print(obj + obj2)
print(obj > obj2)
print(dir(A))


# object parenthesis (__call__)
# it will make the object behave like a function 
# so when we try to call the object using parenthesis it will give error , object student is not callable 

class B:
    pass 

obj = B()
print(callable(obj)) # False
obj() # it will give error 


# but we can do it by using __call__ dunder method
class Student:
    def __call__(self):
        print("Object is called")
s = Student()
s() # Object is called 

# it can also take arguments 
class Student:
    def __call__(self,a,b):
        print(a+b)

stu = Student()
stu(3,4)
# we can check if the object is callable or not using callable
print(callable(stu))

# process how it is converting the object call 
# stu(3,4) -> stu.__call__(3,4)




# using new dunder method 
class Person:
    def __new__(cls, *args, **kwargs):
        print("__new__ called")
        instance = super().__new__(cls)
        return instance

    def __init__(self, name):
        print("__init__ called")
        self.name = name

p = Person("Alice")


