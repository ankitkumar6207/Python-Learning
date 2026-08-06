# syntax 
# separator.join(iterable)

# where:
#     separator is the string inserted between elements.
#     iterable is usually a list or tuple of strings.


words = ["apple", "banana", "mango"]
print(" | ".join(words))


nums = [1, 2, 3]
print(",".join(nums)) #give error 
# because join only works with string 


nums = [1, 2, 3]
print(",".join(map(str, nums)))

