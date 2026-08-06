# What is an run time Exception?
# An exception is an error that occurs while the program is running (runtime).

# try:
#     # Risky code
# except:
#     # Runs if an exception occurs
# else:
#     # Runs only if no exception occurs
# finally:
#     # Always executes



# 1.Specific
#     1.one except with error name between one try & finally
#     2.multiple excepts with respective error name between one try & finally

# 2.Generic
#     1.except :
#     2.except Exception as e :

# 3. custom made exception (raise ) 
# 4. global exception 


# >>>  use of raise : it is used to raise exception at any any place and also it is used to create our own custom exception 
# 1st use case 
try:
    age = -5
    if age < 0:
        raise ValueError("Invalid Age")

except ValueError as e:
    print(e)


# 2nd use case (custom exception)
class InvalidAgeError(Exception):
    pass
try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("You are not eligible to vote.")

    print("You are eligible to vote.")

except InvalidAgeError as e:
    print("Error:", e)


# 3rd use case 
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Cannot withdraw ₹{amount}. Available balance is ₹{balance}."
        )
balance = 5000
try:
    amount = int(input("Enter withdrawal amount: "))
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)
    balance -= amount
    print("Withdrawal Successful")
    print("Remaining Balance:", balance)

except InsufficientBalanceError as e:
    print("Error:", e)



# excetion chaining is a technique in Python that allows you to handle exceptions in a structured manner by linking multiple exceptions together. It enables you to catch an exception, perform some actions, and then raise a new exception while preserving the original exception's context. 
# This is useful for providing more meaningful error messages or for re-throwing exceptions with additional information.


# Here, Python doesn't explicitly indicate that the ValueError was caused by a ZeroDivisionError.


try:
    num = int(input("Enter number: "))
    result = 10 / num

except ZeroDivisionError as e:
    raise ValueError("cant divide by zero") from e

#Now the relationship between the two exceptions is preserved.


#raise is used to create an excetion at any line of code and it can be used to create custom made exception also.




# type of exception which you must know 

# 1. ZeroDivisionError
10 / 0
# output :ZeroDivisionError


# 2. ValueError
int("abc")
# Output: ValueError


# 3. TypeError
10 + "Python"
# Output : TypeError


# 4. IndexError
numbers = [1,2,3]
print(numbers[10])
# Output : IndexError


# 5. KeyError
student = {"name":"Ankit"}
print(student["age"])
# Output : KeyError


# 6. FileNotFoundError
open("abc.txt")
# Output : FileNotFoundError


# 7. AttributeError
name = "Python"
name.append("A")
# An AttributeError occurs when you try to access an attribute or method that the object doesn't have.
# Output : AttributeError


# 8. ModuleNotFoundError
import mymodule123
# Output : ModuleNotFoundError


# 9. NameError
# Python doesn't know the name you're referring to.
print(age)
# Output : NameError


# 10. ImportError
from math import python

# Output ImportError




def exception_demo(choice):

    try:

        if choice == 1:
            print(10 / 0)

        elif choice == 2:
            print(int("abc"))

        elif choice == 3:
            print(10 + "Python")

        elif choice == 4:
            numbers = [1,2,3]
            print(numbers[10])

        elif choice == 5:
            student = {"name":"Ankit"}
            print(student["age"])

        elif choice == 6:
            open("xyz.txt")

        elif choice == 7:
            text = "Python"
            text.append("A")

        elif choice == 8:
            import unknownmodule

        elif choice == 9:
            print(age)

        elif choice == 10:
            from math import python

    except ZeroDivisionError:
        print("ZeroDivisionError")

    except ValueError:
        print("ValueError")

    except TypeError:
        print("TypeError")

    except IndexError:
        print("IndexError")

    except KeyError:
        print("KeyError")

    except FileNotFoundError:
        print("FileNotFoundError")

    except AttributeError:
        print("AttributeError")

    except ModuleNotFoundError:
        print("ModuleNotFoundError")

    except NameError:
        print("NameError")

    except ImportError:
        print("ImportError")

    finally:
        print("Program Finished")


exception_demo(4)


# 2 generic exception / this is also called global exception which catches all the exception

try:
    print(10 / 0)

except Exception as e:
    print(e)


# Python does not have an exception type called "Global Exception." The term usually refers to using except Exception as e to catch most runtime exceptions, or to a centralized exception handler in an application (such as in FastAPI or Flask) that handles uncaught exceptions in one place.

# When is except Exception useful?
# It is useful:
    # At the top level of an application.
    # For logging unexpected errors.
    # As a last safety net.




# Exception is the parent class of most built-in exceptions.

# raising the exception using builtin exception type 
age = -5
if age < 0:
    raise ValueError("Age cannot be negative")



# custom made exception (using raise) , we can create our own excetion 
class InvalidAgeError(Exception):
    pass
age = -2
if age < 0:
    raise InvalidAgeError("Invalid Age")


# Why use finally?
# Because is Difference Between raise and except

# raise
# Used to create or re-throw an exception.

# except
# Used to catch and handle an exception.it always executes, whether an exception occurs or not.


# custom exception 

class InsufficientBalanceError(Exception):
    def __init__(self, balance, withdraw):
        self.balance = balance
        self.withdraw = withdraw
        message = (
            f"Cannot withdraw ₹{withdraw}. "
            f"Available balance is ₹{balance}."
        )
        super().__init__(message)
balance = 5000
try:
    amount = int(input("Enter withdrawal amount: "))
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)

    balance -= amount
    print("Withdrawal Successful")

except InsufficientBalanceError as e:
    print(e)


# we can create own method in custom exception class and we can call that method in except block to get the message of exception

class InvalidMarksError(Exception):
    def __init__(self, marks):
        self.marks = marks
        super().__init__(f"Invalid marks: {marks}")

    def suggestion(self):
        return "Marks should be between 0 and 100."


try:
    marks = int(input("Enter marks: "))

    if marks < 0 or marks > 100:
        raise InvalidMarksError(marks)

except InvalidMarksError as e:
    print(e)
    print(e.suggestion())







