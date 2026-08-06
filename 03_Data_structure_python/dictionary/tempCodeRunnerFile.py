lst = [1,2,3,4,5,6]
target = 7
result = []
def twoSum(lst,target):
    for i in lst:
        for j in lst:
            if lst[i] + lst[j] == target:
                return result.extend(i,j)

print(twoSum(lst,target))