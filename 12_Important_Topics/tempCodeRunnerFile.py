class Dog:
    def sound(self):
        print("Bark")

dog = Dog()
dog.sound()

# output : Bark 

def new_sound(self):
    print("Meow")

Dog.sound = new_sound
dog.sound() # Meow 