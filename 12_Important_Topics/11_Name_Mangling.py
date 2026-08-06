# Name Mangling is Python's way of reducing accidental access to private members.
# It happens when you use double underscores (__) before an attribute or method.

# _ => "This is protected by convention. Please don't access it directly."
#     #   Python deos nothing special 
# __ =>  private variable and here name mangling performed 


# "__variable makes it private."

# That's not completely correct.

# A better answer is:

# "__variable triggers name mangling. Python renames it internally (e.g., _ClassName__variable) to reduce accidental access and prevent name collisions. It is still accessible if you know the mangled name, so it is not true private access like in some other languages."


class Student:

    def __init__(self):
        self.__name = "Ankit"

obj = Student()
print(obj.__name) # it will give error

# python does not encrypt the private variable , it just change the name of  private variables 

# Python simply renamed it internally.

# __name -> _Student__name (_classname__private variable name)
print(obj._Student__name) #it can access the private variable 

# This automatic renaming is called Name mangling 

# why does python do this :
class Parent:
    def __init__(self):
        self.__name = "Parent"


class Child(Parent):

    def __init__(self):
        super().__init__()
        self.__name = "Child"

# without name namgling both the variable will called or one overwrite other 


# with name mangling 
# python store it as

# Parent
# ↓
# _Parent__name
# Child
# ↓
# _Child__name