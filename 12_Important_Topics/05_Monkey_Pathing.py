# Monkey Patching means modifying or replacing or adding the behavior of a class, object, or module at runtime without changing its original source code.

# You change a class or function while the program is running.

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

# Originally
# Dog → Bark

# After Monkey Patching
# Dog → Meow

# We changed the method without editing the original class.


import math
print(math.sqrt(16))

math.sqrt = lambda x : "modified"
# output : modified 
# even built in function also can be monkey pathed but not encouraged to do 

# Why is Monkey Patching Used?
#     Testing (Mocking functions)
#     Fixing bugs temporarily
#     Extending third-party libraries
#     Replacing methods during runtime
