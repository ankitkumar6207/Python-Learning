# Attributes: Variables that hold data about the object.
# Methods: Functions defined inside a class that describe its behavior. 
# Example


class Student:
  def __init__(self, name, grade):
    self.name = name # Attribute
    self.grade = grade # Attribute
    
  def get_grade(self): # Method
    return f"{self.name} is in grade {self.grade}."

# Object creation
student1 = Student("Madhav", 10)
print(student1.get_grade()) # Output: Madhav is in grade 10.

