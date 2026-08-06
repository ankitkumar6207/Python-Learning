#     1. Everyday Basics
# print()
# Displays output on the screen.
# Used for showing results or debugging.
# print("Hello World")
# len()
# Returns the number of items.
# Works with strings, lists, tuples, sets, dictionaries.
# len("Python")      # 6
# len([1, 2, 3])     # 3
# type()
# Returns the data type of a variable.
# type(10)        # int
# type("Hello")   # str
# input()
# Takes input from the user.
# Always returns a string.
# name = input("Enter your name: ")
# 2. Type Casting (Convert Data Types)
# str()
# Converts to string.
# str(100)    # "100"
# int()
# Converts to integer.
# int("25")   # 25
# float()
# Converts to decimal.
# float("3.14")   # 3.14
# bool()
# Converts to True or False.
# bool(1)     # True
# bool(0)     # False
# list()
# Converts to list.
# list((1,2,3))
# tuple()
# Converts to tuple.
# tuple([1,2,3])
# set()
# Converts to set (removes duplicates).
# set([1,2,2,3])   # {1,2,3}
# dict()
# Converts to dictionary.
# dict([(1,"A"), (2,"B")])
# 3. Math Functions
# sum()
# Adds all numbers.
# sum([10,20,30])   # 60
# max()
# Returns the largest value.
# max(5,8,2)    # 8
# min()
# Returns the smallest value.
# min(5,8,2)    # 2
# abs()
# Returns the positive value.
# abs(-15)   # 15
# round()
# Rounds a decimal number.
# round(3.14159,2)   # 3.14
# 4. Ordering & Sequence
# sorted()
# Returns a new sorted list.
# Original data remains unchanged.
# sorted([3,1,2])   # [1,2,3]
# reversed()
# Reverses the sequence.
# list(reversed([1,2,3]))
# # [3,2,1]
# range()
# Generates a sequence of numbers.
# Mostly used in loops.
# for i in range(5):
#     print(i)

# Output:

# 0
# 1
# 2
# 3
# 4
# 5. Loop Utilities
# enumerate()
# Gives both index and value.
# fruits = ["Apple", "Banana"]

# for index, fruit in enumerate(fruits):
#     print(index, fruit)

# Output:

# 0 Apple
# 1 Banana
# zip()
# Combines multiple lists element by element.
# names = ["A", "B"]
# marks = [90, 80]

# for n, m in zip(names, marks):
#     print(n, m)

# Output:

# A 90
# B 80