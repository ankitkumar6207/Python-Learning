#like throw & catch-for this we require super in inheritance. else we can implement inheritance even without super() when not passing parameters

# there is no any super keyword in python it only provides super()builtin method super() is used to call the parent class method.

# Why do we use super()?
#    1. To reuse parent class code.
#    2. To avoid duplicating initialization or other logic.
#    3. To cooperate correctly in multiple inheritance by following the MRO.


class Animal:

    def speak(self):
        print("Animal Speaking")

class Dog(Animal):

    def speak(self):
        print("Dog Speaking")

d = Dog()
d.speak() # it will call the local method which is inside the Dog class
# Parent method is hidden.

# but now i want to call the method of super class 

class Animal:
    def speak(self):
        print("Animal Speaking")
class Dog(Animal):
    def speak(self):
        super().speak()
        print("Dog Speaking")


d = Dog()
d.speak()


#using suer() with initialization of instance variable in child class of parent class
# Without super() you'd have to repeat the initialization logic from the parent class.


# Rule of thumb
# If the child completely replaces the parent's initialization, you may not need super().
# If the child extends the parent's initialization (which is the most common case), use super().

class Person:
    def __init__(self, name="Ankit"):
        self.name = name
        self.id = 101

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

s = Student("Ankit",23)
print(s.name)
print(s.age)
print(s.id)


class Person:
    def __init__(self, name):
        if not name:
            raise ValueError("Name cannot be empty")
        self.name = name

#validation passes completely to child class using super() and we can use it in child class also
# class Student(Person):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

obj = Student("",23)
print(obj.name)
print(obj.age)




