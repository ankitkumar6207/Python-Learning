
class Person:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"Name = {self.name}")


class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def show(self):
        super().show()
        print(f"Grade = {self.grade}")


class UgStudent(Student):
    def __init__(self, name, grade, year):
        super().__init__(name, grade)
        self.year = year

    def show(self):
        super().show()
        print(f"Year = {self.year}")


ob = UgStudent("Ankit", "A", "2nd Year")
ob.show()