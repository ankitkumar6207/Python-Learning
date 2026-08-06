def numbers():
    yield 1
    yield 2

# Uses yield
# Returns one value at a time
# Memory efficient


# can we re iterator through a generator when once it is done 
# no, A generator is exhausted after it has produced all its values. It doesn't restart automatically.
# If you want to iterate again, create a new generator:

# there are three ways to fetch generator value 
# 1. using next() : print(next(gen))
# 2. using for loop : for value in gen:
#                        print(Value)
# 3. convert it into collection 
#   list(gen)
#   tuple(gen)



# A generator doesn't store all values. It generates them one at a time, so it doesn't support indexing.

# if gen is generator and you will try to use indexing it will error 
print(gen[2])

# 2. return vs yield 
# return ends the function.
# yield pauses the function and resumes later.

# 3. next() with generator 
g = numbers()
print(next(g))
print(next(g))


# generator vs iterator 
# Iterator	                Generator
# Written using a class	    Written using a function
# Need __iter__()	           No
# Need __next__()	           No
# More code	                Less code
# Manual implementation	    Automatic

# list vs generator 
lst = [i for i in range(100)]
# it will generate all the element in one go 
print(lst)


gen = (i for i in range(100000))
# it will give value oen by one 
print(next(gen))
print(next(gen))

print(next(gen))
# using for loop 
for i in gen:
    print(i)



def generate():
    for i in range(10):
        yield i 

print(next(generate()))
for i in generate():
    print(i)

