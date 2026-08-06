#custom iterator
# "Can you create an iterator without writing __iter__() and __next__()?"


# Yes. By using a generator function with the yield keyword. Python automatically creates an iterator object and manages __iter__() and __next__() internally.


# use case 
# It processes data one element at a time, which saves memory and is useful for large datasets or streaming data.


# 1. Iterable vs Iterator
numbers = [1,2,3]
print(iter(numbers))

    # List is an iterable.
    # iter() converts it into an iterator.
    # Iterator remembers its current position.

# 2. iter() and next()

numbers = [1,2,3]
it = iter(numbers)
print(next(it))
print(next(it))
print(next(it))

# iter is used to make this iterable object to iterator 
# and next is used to fetch the value one by one 

# 3. StopIteration
numbers = [1]

it = iter(numbers)

print(next(it))
print(next(it)) #raise exception stopIteration
# once the data exausted , python raises stopIteration 


# 4. How for loop works internally (most impo , keep it in mind)
for i in numbers:
    print(i)

# internally 
it = iter(numbers)

while True:
    try:
        value = next(it)
        print(value)
    except StopIteration:
        break


# 5. custom iterator 

class SkipIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration

        value = self.data[self.index]
        self.index += 2
        return value

numbers = [1,2,3,4,5,6,7,8,9,10]
obj = SkipIterator(numbers)
for i in obj:
    print(i)




class Skip:
    def __init__(self,data):
        self.data = data 
        self.index = 0
    def __iter__(self):
        return self 
    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration 
        value = self.data[self.index]
        self.index += 3 
        return value 
num = [1,2,3,4,5]
obj = Skip(num)
for i in obj:
    print(i)


lst = [1,2,3,4,5]

it = iter(lst)
counter = 1

for i in it:
    if i % 2==0:
        print(i)
    counter +=2

