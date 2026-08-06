# A descriptor is an object that controls how an attribute is accessed, modified, or deleted.

# __get__()

# __set__()

# __delete__()

class Positive:

    def __get__(self, obj, objtype):
        return obj._age

    def __set__(self, obj, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        obj._age = value


class Person:

    age = Positive()


p = Person()

p.age = 25

print(p.age)




class Positive:
    def __get__(self, obj, objtype):
        return obj._salary
    def __set__(self, obj, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        obj._salary = value

class Employee:
    salary = Positive()
emp = Employee()
emp.salary = 50000
print(emp.salary)


