#One child has multiple parents.


class Student:
    def __init__(self, name):
        self.name = name

    def show_student(self):
        print(f"Name = {self.name}")


class Sports:
    def __init__(self, game):
        self.game = game

    def show_sports(self):
        print(f"Game = {self.game}")


class Result(Student, Sports):
    def __init__(self, name, game):
        super().__init__(name)
        Sports.__init__(self, game)

    def show(self):
        super().show_student()
        self.show_sports()


ob = Result("Ankit", "Cricket")
ob.show()