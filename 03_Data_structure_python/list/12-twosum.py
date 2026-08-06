nums = [2,7,11,15]
target = 9

# [0,1]
 
#  optimal solution O(n)
nums = [2,7,11,15]
target = 9

d = {}

for i, num in enumerate(nums):
    diff = target - num

    if diff in d:
        print([d[diff], i])

    d[num] = i



# without dictionary 
nums = [2,7,11,15]
target = 9

for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            print([i, j])

