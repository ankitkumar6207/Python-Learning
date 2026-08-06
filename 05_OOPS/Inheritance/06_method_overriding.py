# Method Over riding 
class Animal:
    def sound(self):
        print("Animal Sound")

class Dog(Animal):
    def sound(self):
        print("Dog bark")

Dog().sound()

# we can use super() method to get the parent class method 
