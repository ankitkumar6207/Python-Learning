# Polymorphism in Python: Same method but different output
# Polymorphism allows methods in different classes to have the same name but behave differently depending on the object that is calling them. This allows for flexibility and code reuse, as the same method name can be used for different types of objects.


# Polymorphism means "one interface, many forms."
# In simple words:
# The same method name behaves differently for different objects.


# Polymorphism is the ability of the same interface (method, function, or operator) to exhibit different behaviors depending on the object or data type it operates on. In Python, it is primarily achieved through method overriding and duck typing.





# doesn't know whether it received a Dog, Cat, or Cow.
# It simply calls
# animal.speak()
# Each object behaves differently.


# Even Python's built-in functions are polymorphic.
print(len("Python")) # 6
print(len([1,2,3,4])) # 4

#+ is also example of polymorphism 
print(2 + 3) # 5
print("Hello"+"world")



# Types of Polymorphism in Python
#     1. Compile-Time Polymorphism
#         This is achieved by method overloading in languages like Java.
#         Python does not support traditional method overloading.
#         Instead, it uses:
#             Default arguments
#             *args
#             **kwargs
#     2. Run-Time Polymorphism ✅
#     Achieved using
#     Method Overriding and Inheritance


# method overloading is not supported in python 
# No, Python does not support traditional method overloading natively. In languages like Java or C++, you can define multiple methods with the exact same name but different parameters. In Python, if you define multiple methods with the same name, the interpreter will overwrite all previous definitions and only the last defined method will be executed

# Python does not support traditional method overloading because a class can have only one method with a given name. If multiple methods have the same name, the last definition overrides the previous ones. Instead of overloading, Python uses default arguments, *args, and **kwargs to achieve similar flexibility.



# 3 Native Ways to Simulate Overloading
# 1. Default Arguments (Varying Number of Inputs)
class Calculator:
    # Set default values to None or specific fallback numbers
    def add(self, a, b, c=0):
        return a + b + c

calc = Calculator()
print(calc.add(2, 3))     # Works with 2 arguments (Outputs: 5)
print(calc.add(2, 3, 4))

# 2. Variable-Length Arguments (*args and **kwargs)
class Display:
    def show_data(self, *args):
        for arg in args:
            print(arg)

d = Display()
d.show_data("Hello")
d.show_data(1, 2, 3, "Python")



class Calculator:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):
        return a + b + c

obj = Calculator()
obj.add(1, 2)# it will give error as add() with 3 arguments will be executed now
# The first add() is overwritten.
# Because Python keeps only the last add() method.

# Why did Python choose this design?
# Python is a dynamic language.
# Instead of creating multiple methods with the same name, Python encourages:

# 1. Default arguments
# 2. Variable arguments (*args)


# run time polymorphism example 
# Parent Class
class Animal:
    def sound(self):
        print("Animal makes a sound")

# Child Class 1
class Dog(Animal):
    def sound(self):       # Overriding
        print("Dog barks")

# Child Class 2
class Cat(Animal):
    def sound(self):       # Overriding
        print("Cat meows")
        
# Runtime Polymorphism
animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()







# Duck typing 
# Python follows a concept called Duck Typing.
# "If it walks like a duck and quacks like a duck, treat it as a duck."
# Meaning:
# Python doesn't care about the object's class.
# It only cares whether the required method exists.


class Dog:
    def speak(self):
        print("Bark")

class Cat:
    def speak(self):
        print("Meow")

class Cow:
    def speak(self):
        print("Moo")

def animal_sound(animal):
    animal.speak()

animal_sound(Dog())
animal_sound(Cat())
animal_sound(Cow())


# Python never checks
# isinstance(obj, Dog)

# It simply checks
# "Does this object have a speak() method?"
# If yes, call it.
# That's called Duck Typing, and it's one of Python's biggest strengths.