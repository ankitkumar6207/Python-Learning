# Encapsulation in Python: Restricting direct access to attributes & methods Encapsulation restricts access to certain attributes or methods to protect the data and enforce controlled access.

# What is Encapsulation?

# Encapsulation means wrapping data (variables) and methods (functions) together into a single unit (class) and controlling direct access to the data.

# In simple words:
# Hide the data and provide controlled access to it.


# In an atm you can withdraw money, deposit Money , check balance 
# but you can not change the balance data in bank database

class BankAccount:
    def __init__(self):
        self.__balance = 1000

    # def deposit(self, amount):
    #     self.balance += amount

    def show_balance(self):
        return self.__balance

acc = BankAccount()
# acc.deposit(500)
print(acc.show_balance())


# Both method wrapped inside one class.
# This is encapsulation.

# Data Hiding : python provides three level of data hiding 
# 1. public  
class Student:
    def __init__(self):
        self.name = "Ankit"
s = Student()
print(s.name)

# 2. Protected  single underscore 
class Student:

    def __init__(self):
        self._name = "Ankit"

print(s._name())

# The underscore is just a convention that says:
# "Please don't access this directly."


# 3. Private : double underscore 
class Student:
    def __init__(self):
        self.__name = "Ankit"
print(s.__name()) #Attribute Error

# Python performs name mangling internally.
# It actually stores it as:

# _Student__name

# You can still access it (not recommended):

print(s._Student__name)
# So Python's private members are meant to discourage direct access rather than make it impossible.

# so to access private varible we can use getter and setter to get and set the values of private varibles 

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance      # Private variable

    # Getter Method
    def get_balance(self):
        return self.__balance

    # Setter Method
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative")


# Create Object
account = BankAccount(5000)
# Getter
print("Current Balance:", account.get_balance())
# Setter
account.set_balance(10000)
print("Updated Balance:", account.get_balance())



