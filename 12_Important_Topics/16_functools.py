# functools provides utilities for working with functions.

# a) reduce()
from functools import reduce

numbers = [1,2,3,4]

print(reduce(lambda x,y:x+y, numbers))


from functools import reduce
numbers = [10, 25, 5, 40, 18]
largest = reduce(lambda x, y: x if x > y else y, numbers)
print(largest)

# b) wraps()
# Used inside decorators.

from functools import wraps

def logger(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        print("Calling Function")

        return func(*args, **kwargs)

    return wrapper

# Without @wraps, the original function's metadata (like __name__ and __doc__) gets replaced by the wrapper's metadata.


# c) lru_cache()
# Caches function results.

from functools import lru_cache

@lru_cache
def fib(n):
    if n < 2:
        return n

    return fib(n-1) + fib(n-2)

print(fib(4))

# Very fast because previous results are reused.


