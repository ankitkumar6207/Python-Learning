# move negative to left 

nums = [-1,2,-3,4,-5]

negative = []
positive = []

for i in nums:

    if i < 0:
        negative.append(i)

    else:
        positive.append(i)

print(negative + positive)


# list comprehension 
nums = [-1,2,-3,4,-5]

result = [i for i in nums if i<0] + [i for i in nums if i>=0]

print(result)

