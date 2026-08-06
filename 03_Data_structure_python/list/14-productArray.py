# 3. Product of Array Except Self
input = [1,2,3,4]
output = [24,12,8,6]

nums = [1,2,3,4]

n = len(nums)

left = [1]*n
right = [1]*n

for i in range(1,n):
    left[i] = left[i-1]*nums[i-1]

for i in range(n-2,-1,-1):
    right[i] = right[i+1]*nums[i+1]

result = []

for i in range(n):
    result.append(left[i]*right[i])

print(result)

