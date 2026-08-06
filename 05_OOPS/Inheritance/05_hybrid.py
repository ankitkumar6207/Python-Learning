#Combination of two or more inheritance types.

    #     A
    #   /   \
    #  B     C
    #   \   /
    #     D


class Person:
    def __init__(self, name):
        self.name = name

    def show_person(self):
        print(f"Name = {self.name}")


class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def show_student(self):
        self.show_person()
        print(f"Grade = {self.grade}")


class Sports(Person):
    def __init__(self, name, game):
        super().__init__(name)
        self.game = game

    def show_sports(self):
        self.show_person()
        print(f"Game = {self.game}")


class UgStudent(Student, Sports):
    def __init__(self, name, grade, game):
        Student.__init__(self, name, grade)
        Sports.__init__(self, name, game)

    def show(self):
        self.show_student()
        self.show_sports()


ob = UgStudent("Ankit", "A", "Football")
ob.show()