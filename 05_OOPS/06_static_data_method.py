
# static data 
# In Python, there is no separate keyword called static for variables like in Java or C++.What many people call static data is actually a class variable.

# class Student:
#     college = "KIIT"

# heres the class varialbe is also called as static data 

# What is a Static Method?
# A static method is a method that doesn't use self or cls.
# It belongs to the class only for organization.


class Student:
    college = "KIIT"
    @staticmethod
    def greet(a,b):
        print("Welcome to Python")
        return a+b

Student.greet(6,8)  # Output: Welcome to Python
S1 = Student()
S1.greet(3,4)  # can also call using object but it is not recommended as static method is not related to object but class only

# No object is needed.
# No instance variable.
# No class variable.
# It simply performs a calculation.


class Bank:
    @staticmethod
    def calculate_interest(amount):
        return amount * 0.08

print(Bank.calculate_interest(10000))


# Does this method need

#     Account Number? ❌
#     Customer Name? ❌
#     Bank Name? ❌


class Student:

    college = "KIIT"
    def instance_method(self):
        print(self.college)
    @classmethod
    def class_method(cls):
        print(cls.college)
    @staticmethod
    def static_method():
        print(Student.college)

# Instance Method
# Uses  self

# Can access
#     Instance variables ✅
#     Class variables ✅


# Class Method
# Uses cls

# Can access
#     Class variables ✅
#     Instance variables ❌


# Static Method
# Uses
# No self
# No cls

# Can access
#     Instance variables ❌ (unless you explicitly pass an object)
#     Class variables ❌ (unless you refer to them by the class name, e.g. Student.college)

# It behaves like a normal function placed inside a class.