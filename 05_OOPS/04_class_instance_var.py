# Class Variable :
# A class variable is shared by all objects
# It is defined inside the class but outside any method.

# college is the class variable and it is shared by all objects of the class Student. Each object has its own instance variables (name and age) that are unique to that object.

# Student Class
# -------------
# college = KIIT

# Object s1
# ----------
# name = Ankit
# age = 23

# Object s2
# ----------
# name = Rahul
# age = 22

# Instance Variable
# Instance variables belong to each object individually.

# class data can be accessible using class name or object name also 

class Employee:
    office_name = "Mindteck Private Limited" 
    #a variable that is declared outside all methods but within class is  class variable  
    #Class variables can be shared across all objects but instance variables cannot be shared

    def __init__(self, a):   
        self.name = a  #instance variable which is like a local variable
        # These are called attributes or instance or data variables.
        print(self.name)

    def show(self):
        print(f'this is {self.name}')


print(Employee.office_name)
emp1 = Employee("Ram")
print(emp1.office_name)

emp2=Employee('nida')
print(emp2.office_name)

emp=Employee('jyothi')
emp.show()