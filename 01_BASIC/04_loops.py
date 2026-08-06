# while loop
# • A while loop keeps running as long as a condition is true.
# • It is generally used when you don’t know how many iterations will be 
# needed beforehand, and loop continues based on a condition. 

# for loop
# • A for loop iterates over a sequence (like a strings, list, tuple, or range) and 
# runs the loop for each item in that sequence. 
# • It is used when you know in advance how many times you want to repeat a 
# block of code.

# Using range() Function
# To repeat a block of code a specified number of times, we use the range() function.
# The range() function returns a sequence of numbers, starting from 0 by default, 
# increments by 1 (by default), and stops before a specified number.

# Syntax:
# range(stop)
# range(start, stop)
# range(start, stop, step)

# Loop Control Statements
# Loop control statements allow you to alter the normal flow of a loop.
# Python supports 3 clauses within loops:
# • pass statement
# • break Statement
# • continue Statement


# Nested Loops in Python
# Loop inside another loop is nested loop. This means that for every single time the outer 
# loop runs, the inner loop runs all of its iterations.
# Why Use Nested Loops?
# • Handling Multi-Dimensional Data: Such as matrices, grids, or lists of lists.
# • Complex Iterations: Operations depend on multiple variables or dimensions.
# • Pattern Generation: Creating patterns, such as in graphics or games.

# Example: Print numbers from 1 to 3, for 3 times using for-for
# nested loop
for i in range(3): # Outer for loop (runs 3 times)
  for j in range(1,4):
     print(j)
  print()

 #Example: Print prime numbers from 2 to 10
for num in range(2, 10):
 for i in range(2, num):
  if num % i == 0:
   break
 else:
  print(num)

  