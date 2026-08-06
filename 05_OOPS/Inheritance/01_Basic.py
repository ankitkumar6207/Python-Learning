# Inheritance means one class acquires the properties and methods of another class.
# it is an oops imoprtant feature where a child class can inherit one or all the properties and attributes from its parent class. 


# Depending on your design and what you are trying to accomplish, you have three primary ways to utilize inherited classes

# Create only a Parent class object: If you only need base-level functionality, you instantiate the parent class. This object will not have access to any properties or methods specific to the child class.

# Create only a Child class object: By instantiating the child class, you gain access to both its own features and all the inherited properties/methods of the parent class.

# Create neither (Static / Abstract approaches): If the parent or child classes consist entirely of static methods or act as abstract base classes, you may not need to instantiate them at all to use their functionality.


#single inheritance

class Student:
    def __init__(self,name,grade):
        self.name = name 
        self.grade = grade 
    def show(self):
        print(f"name = {self.name} and grade = {self.grade}")

class UgStudent(Student):
    def __init__(self,name,grade,year):
        super().__init__(name,grade)
        self.year = year 
    def show(self):
        super().show()
        print(f"year = {self.year}")

ob1 = UgStudent("Ankit","A",'2nd year')
ob = Student("Rahul","B")
ob.show()
ob1.show()



# Types of Inheritance
# There are 5 types in Python.

# 1. Single Inheritance
# 2. Multilevel Inheritance
# 3. multiple Inheritance
# 4. Hierarchical Inheritance
# 5. Hybrid Inheritence

