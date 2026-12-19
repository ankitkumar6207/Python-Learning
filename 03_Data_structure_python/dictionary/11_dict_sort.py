d = {
    'A':20,
    'B':10,
    'C':30
}

result = dict(sorted(d.items(), key=lambda x:x[1]))



print(result)

# equate dictonaries 
d1 = {'A':1,'B':2}
d2 = {'B':2,'A':1}
print(d1 == d2)



lst = [1,2,3,4,5,6]
target = 7
lst = []
def twoSum(lst,target):
    for i in lst:
        for j in lst:
            if lst[i] + lst[j] == target:
                lst.extend([i,j])
                return lst

print(twoSum(lst,target))