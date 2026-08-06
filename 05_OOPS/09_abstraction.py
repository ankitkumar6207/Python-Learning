# Abstraction means hiding the implementation details and showing only the essential functionality to the user.


# Abstraction is the process of hiding implementation details and exposing only the essential functionality. In Python, abstraction is commonly implemented using Abstract Base Classes (ABC) and the @abstractmethod decorator, which ensures that child classes provide implementations for required methods.
    
# The user knows what to do, but not how it is done.

# real time example : car 

# Python provides abstraction using the abc (Abstract Base Class) module.
# from abc import ABC, abstractmethod
# ABC → Makes a class an abstract class and abstract class must have atleast one abstract method.
# and abstract class cant be instantiated. It can only be inherited by child classes.
# @abstractmethod → Declares a method that every child class must implement.

# the abstract class can not be instantiated and the method inside the class must be only with declaration and it must be defined in all the child class of the parent class.

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Bark")


class Cat(Animal):

    def sound(self):
        print("Meow")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# What happens if the child doesn't implement the abstract method?
class Dog(Animal):
    pass

dog = Dog()

# TypeError:
# Can't instantiate abstract class Dog
# with abstract method sound

# Because every child of Animal must implement sound().

# Why do we use Abstraction?

# Suppose you're building a payment application. Every payment method must have a pay() method.

# Instead of trusting every developer to remember, you enforce it with an abstract class.


from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class CreditCard(Payment):
    def pay(self):
        print("Paid using Credit Card")

class UPI(Payment):
    def pay(self):
        print("Paid using UPI")

class PayPal(Payment):
    def pay(self):
        print("Paid using PayPal")

payments = [CreditCard(), UPI(), PayPal()]

for p in payments:
    p.pay()



#  Abstraction vs Encapsulation
# Abstraction	                      Encapsulation
# >Hides implementation details	  Protects data from direct access
# >Focuses on what an object does	  Focuses on how data is protected
# >Uses abstract classes (ABC) 
# and @abstractmethod modifiers/             Uses classes and access                         conventions (public, _protected, __private)



