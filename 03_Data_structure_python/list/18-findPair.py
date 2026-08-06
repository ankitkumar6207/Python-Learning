# 9. Find Pair With Given Sum
nums = [1,4,5,6,7]
target = 11
d = {}

for num in nums:
    diff = target-num
    if diff in d:
        print(diff,num)
    d[num] = True

# without dictionary 
nums = [1,4,5,6,7]

target = 11

for i in range(len(nums)):
    for j in range(i+1,len(nums)):

        if nums[i]+nums[j]==target:
            print(nums[i],nums[j])