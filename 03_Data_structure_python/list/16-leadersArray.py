# A leader is greater than all elements to its right.
17, 5, 2
nums = [16,17,4,3,5,2]

leader = nums[-1]

result = [leader]

for i in range(len(nums)-2,-1,-1):

    if nums[i] > leader:
        leader = nums[i]
        result.append(leader)

print(result[::-1])

