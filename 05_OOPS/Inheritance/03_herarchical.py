#One parent → Multiple children

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def show(self):
        print(f"Name = {self.name}")
        print(f"Grade = {self.grade}")


class UgStudent(Student):
    def __init__(self, name, grade, year):
        super().__init__(name, grade)
        self.year = year

    def show(self):
        super().show()
        print(f"Year = {self.year}")


class PgStudent(Student):
    def __init__(self, name, grade, specialization):
        super().__init__(name, grade)
        self.specialization = specialization

    def show(self):
        super().show()
        print(f"Specialization = {self.specialization}")


ug = UgStudent("Ankit", "A", "2nd Year")
pg = PgStudent("Rahul", "B", "Data Science")

ug.show()
print()

pg.show()
