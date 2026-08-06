# 01 >> os module provides a way to interact with the operating system. It allows you to perform various tasks such as creating directories, listing files, changing the current working directory, and removing directories.
import os
os.mkdir('tcsPython')
os.listdir()
os.getcwd()
os.chdir('C:\\Users\\umme asma\\Desktop\\Practice\\TCS6JUNE2026')
os.getcwd()
os.rmdir('C:\\Users\\umme asma\\Desktop\\Practice\\TCS6JUNE2026\\pythonDataEngineerTCS\\tcsPython')


# 2 >> random module provides functions for generating random numbers and performing random operations. It can be used to generate random integers, floating-point numbers, and even select random elements from a list or sequence.

#The random module is used to generate random numbers, randomly choose items, shuffle data, and generate random samples.

import random
# 1. Returns a random floating-point number between 0.0 and 1.0. 
print(random.random())

# 2. randint(a, b) : Returns a random integer between a and b (both inclusive).
print(random.randint(2,10))

# 3. randrange() Works like range() but returns one random value.
import random 
print(random.randrange(1,10,2)) 
# we can give step to randrange() funciton 


# 4. uniform(a, b) Returns a random floating-point number.
print(random.uniform(1,10)) # 5.7632

# 5. choice() Returns one random element. works on list, tuple, string, etc.
import random
fruits = ["Apple", "Banana", "Mango", "Orange"]
print(random.choice(fruits))
print(random.choice("hello")) # o

# 6. choices() Returns multiple random elements.

import random
fruits = ["Apple", "Banana", "Mango"]
print(random.choices(fruits, k=5))
#duplicates are allowed in choices() function

# output : ['Apple', 'Apple', 'Mango', 'Banana', 'Apple']


# 7. sample() : Returns unique random elements.

import random
numbers = [10,20,30,40,50]
print(random.sample(numbers,3)) # [20, 40, 10]

# 8. shuffle() Shuffles a list.

import random
numbers = [1,2,3,4,5]
random.shuffle(numbers)
print(numbers) # [3,5,1,4,2]

# 9. seed() Produces the same random sequence every time.

import random
random.seed(1) # can any number you provide in seed() function
print(random.randint(1,100))
print(random.randint(1,100))






import random
random.randrange(1,6)

random.choice(['ankit','akash','gurumurthy','vaishali','muskaan'])

team1=['ankit','akash','gurumurthy','vaishali','muskaan']
print(team1)
random.shuffle(team1)
print(team1)


# Task
# choose a person, choose challenge for that person
# output should be
# ankit has to perform mimcry
# same person & challenge should not be repeated.

import random
team=['ankit','vaishali','muskaan','gurumoorthy','akash']
dit={1:'singing',2:'Dancing',3:'Mimcry'}
for i in range(len(team)):
    person=random.choice(team)
    team.remove(person)
    task=random.randrange(1,3)
    print(f"{person} has to do {dit[task]}")


import random
num = random.randrange(1,50)
print(f"Table of {num}:\n")
for i in range(1, 5):
    print(f"{num} x {i} = {num * i}")


# 03 >> math module provides mathematical functions and constants. It includes functions for performing mathematical operations such as square root, trigonometric calculations, logarithmic calculations, and more.


import math
math.ceil(9.2)
math.floor(9.7)
math.radians(180)    #converting 180 degrees to radians
math.degrees(math.pi) #converting radians to degrees 
math.tan(math.radians(30))
math.sin(math.radians(30))
math.cos(math.radians(30))
math.sqrt(81)
9*9
math.pow(2,8)
math.log(10)
math.log10(12)
math.exp(2)
7.38905609893065
math.e**2
7.3890560989306495



#User Defined Modules
import voter   #from voter import * voter is a module containing voterC() and interview() functions
voter.voterC()


from voter import voterC, interview   #to make ur imports specific
voterC()
interview()










