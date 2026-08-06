#generate all at a time but  print one at a time(iter() & next())
#Iter() & next() is used to generate & iterate through sequence . storing all at a time


# An iterator lets you access elements one at a time instead of all at once.The main purpose is to traverse (iterate over) a collection in a controlled way.

# Think of it like reading a book.
    # List = The entire book.
    # Iterator = Your bookmark. It remembers which page you're currently on.

# for loop also uses iterator internally 

from git import List


list = [1, 2, 3, 4, 5]
print(list[0])
print(list[1])
print(list[2])      

# we can do this but 
list = [1, 2, 3, 4, 5]
# Create an iterator object from the list
itr = iter(List)

print(next(itr))  # Output: 1
print(next(itr))  # Output: 2   

# we can do indexing also but let suppose you have one million records then you can not do indexing so we use iter() & next() to generate all at a time but print one at a time.


lst = [1, 2, 3, 4, 5]
itr = iter(lst)

print(next(itr))
print(next(itr))


for item in itr:
    print(item)



# Iterator → You write the machinery yourself.
# __iter__()
# __next__()

# Generator → Python writes the machinery for you.
# yield


class SkipIterator:
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.num <= 10:
            value = self.num
            self.num += 2      # Skip one number
            return value
        else:
            raise StopIteration


obj = SkipIterator()
for i in obj:
    print(i)


# given a list of numbers 

class SkipIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            value = self.data[self.index]
            self.index += 2      # Skip one element
            return value
        else:
            raise StopIteration


numbers = [10, 20, 30, 40, 50, 60, 70]

obj = SkipIterator(numbers)

for i in obj:
    print(i)
