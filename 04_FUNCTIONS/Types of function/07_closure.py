# A closure is an inner function that retains access to the variables of its enclosing (outer) function even after the outer function has finished execution.



# closure follows LEGB : local , Enclose(outer function),Global then builtin scopes , method, variable, anything .

# condition for defining closure :
#     1. it must be defined in nested function 
#     2. it must refer to a variable nonlocal to it (does not mean global)
#     3. the enclosing scope must return this function

# closure : A nested function that capture variables from its enclosiging scope and continures to access them even after the outer function has finished execution 

#avoid global variable 
# simple example of closure 
def outer():
    message = "Hello Ankit"

    def inner():
        print(message)

    return inner

greet = outer() # here the outer function is called and it returns the inner function, which is then assigned to the variable greet. The inner function retains access to the message variable from the outer function's scope, even after the outer function has finished executing.
greet() # Hello Ankit


# simle way to find multiplication of 2 numbers 
def multiply(number, multiplier):
    return number * multiplier

def multilier(x):
    def multily(num):
        return num * x 
    return multily

double = multilier(2)
print(double(5))  # Output: 10

