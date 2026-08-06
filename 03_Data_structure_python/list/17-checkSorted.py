nums = [1,2,3,4]

flag = True

for i in range(0,len(nums)-1):

    if nums[i] > nums[i+1]:
        flag = False
        break

print(flag)