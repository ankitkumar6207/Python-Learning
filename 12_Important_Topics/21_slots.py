# __slots__ is a special feature in Python that restricts creation of new attributes of class ,  which attributes an object can have and reduces memory usage by preventing the creation of an instance __dict__. it is used for memory optimisation.

class Hello:
    name = "Ankit"
    id = 23 

obj = Hello()
obj.location = "Benglore"
print(obj.location)
print(obj.__dict__)
print(Hello.__dir__)
print(dir(Hello)) #it will print everthing about the object, how many attributes are there and all method , like dunder method, method

# it will add this location attribute 


# so when we add attributes of any class using an object , it will create one dictionary of that , and let suppose we want to build 1000 attributes then it is just wasting the memory and so to ristrict this we use slot 

# Normally, every object stores its attributes inside a dictionary called __dict__.

class Employee:
    pass

e = Employee()
e.name = "Ankit"
e.age = 23

print(e.__dict__)
# python creates dictionary for every object, a dictionary is flexible but consumes extra memory , imagine creating 100000 objects of Employee class then it will take alot of space 



class Student:

    __slots__ = ("name", "age")

s = Student()

s.name = "Ankit"
s.age = 23

print(s.name)
print(s.age)


# now python doesnt create __dict__ for each object , Instead, it allocates fixed space for only the attributes listed in __slots__.

s.city = "ranchi"
# it will give error 
# AttributeError:
# 'Student' object has no attribute 'city'


# when you want benefit of both 
class Student:
    __slots__ = ("name", "__dict__")

s = Student()
s.name = "Ankit"
s.city = "Ranchi"

print(s.__dict__)