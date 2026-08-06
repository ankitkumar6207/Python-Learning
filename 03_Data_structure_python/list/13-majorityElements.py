# nums = [2,2,1,1,1,2,2]
# output 2 

nums = [2,2,1,1,1,2,2]
freq = {}

for i in nums:
    freq[i] = freq.get(i,0) + 1

for k,v in freq.items():
    if v > len(nums)//2:
        print(k)

# without dictionary 
nums = [2,2,1,1,1,2,2]

major = max(nums, key=nums.count)

print(major)