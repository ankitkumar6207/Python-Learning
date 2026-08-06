# A property lets you access a method like an attribute.

# Without Property
class Student:

    def get_name(self):
        return "Ankit"

s = Student()

print(s.get_name())

#With Property
class Student:

    @property
    def name(self):
        return "Ankit"


s = Student()
print(s.name)


# looks like method is called as an variable 


# property setter 
class Student:

    def __init__(self):
        self._age = 0

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):

        if value < 0:
            raise ValueError()

        self._age = value


s = Student()
s.age = 20
print(s.age)





class Student:

    def __init__(self):
        self._age = 0

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):

        if value < 0:
            raise ValueError("Age cannot be negative")

        self._age = value


s = Student()

s.age = 23

print(s.age)



class set:
    def __init__(self):
        self._age = 0 

    @property
    def age(self):
        return self._age 

    @age.setter
    def age(self,value):
        if value < 0:
            raise ValueError("age cannot be negative")
        self._age = value 

s = set()
s.age = 23
print(s.age)