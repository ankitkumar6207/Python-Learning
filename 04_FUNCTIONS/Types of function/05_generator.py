# A generator produces values one at a time, only when they are needed, instead of creating all values at once.

# Think of it like this:
# List = Bucket of Water 🪣
# A list fills the entire bucket before giving it to you.

numbers = [1, 2, 3, 4, 5]

# Generator = Water Tap 🚰
# A generator gives you one glass of water whenever you ask.
# It doesn't store everything.


# generator exaple 

def create_cubes(): 
	for x in range(10):
		yield x**3       #this will generate values as we need, instead of storing all values in memory

g = create_cubes()
print(next(g)) 
print(next(g)) # Output: 1
print(next(g)) # Output: 8

# we can fetch all data using for loop also
for x in create_cubes():
	print(x)



      
def numbers():
    yield 1
    yield 2
    yield 3


# Real-Life Uses
#     Generators are commonly used for:
#     Reading very large files.
#     Processing millions of database records.
#     Streaming API responses.
#     Infinite sequences (like continuously generating IDs or timestamps).
#     Data pipelines where records are processed one by one.


# without generators 
with open("log.txt") as file:
    lines = file.readlines()

# it will read the entire file at once and store it in memory. If the file is huge, it can consume a lot of memory. 

# with generator  
def read_file():
    with open("log.txt") as file:
        for line in file:
            yield line

for line in read_file():
    print(line)




# custom generator 
def count_up_to(maximum):
    """A custom generator function that counts from 1 to maximum."""
    count = 1
    while count <= maximum:
        yield count  # Pauses execution and returns the value
        count += 1

# Using the custom generator
counter = count_up_to(3)

print(next(counter))  # Outputs: 1
print(next(counter))  # Outputs: 2
print(next(counter))  # Outputs: 3
# Calling next(counter) again will raise a StopIteration exception




# Generator expression and comprehensino 
# A simple generator that yields squares of numbers
squares_gen = (x ** 2 for x in range(1, 4))

for num in squares_gen:
    print(num)  # Outputs: 1, then 4, then 9
