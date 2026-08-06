class Person:
    def __init__(self, name):
        if not name:
            raise ZeroDivisionError("Name cannot be empty")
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