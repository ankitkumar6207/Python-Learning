# its an alternative to loops, where a function calls itself to solve a problem. Recursive functions are often used to solve problems that can be broken down into smaller subproblems of the same type.


#Recursive Function
def factorial(n=0):
    """Calculates the factorial of a non-negative integer  """
    # Base case: if n is 0, the factorial is 1
    if n == 0:
        return 1
    # Recursive case: multiply n by the factorial of n-1
    else:
        return n * factorial(n-1)

factorial(4) #4*3*2*1



    
