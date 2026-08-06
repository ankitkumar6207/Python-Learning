def add():
    '''hello this is not for you'''
    print(2+4)

add()
print(add.__name__)
print(add.__doc__)

import numpy as np 
lst = [1,2,4]
print(lst * 3)
arr = np.array(lst)
print(arr * 3)

import numpy as np
arr1  = np.array([[[[1,2,3],[1,2,4],[1,2,3]]]])
print(arr1)

print(arr1.shape)
print(arr1.size)
print(arr1.ndim)
print(arr1.dtype)
print(type(arr1))

zero_arr = np.zeros((3,4))
print(zero_arr)



def decorator(func):
    def wrapper(*args,**kwargs):
        print("Finding factorial")
        res = func(*args,*kwargs)
        return res 
    return wrapper 

def fact(n):
    fact = 1 
    for i in range(1,n+1):
        fact = fact * i 
    return fact 

print(fact(4))


iterator 
lst = [1,2,3,4,5]





lst = [1,2,4,2,1]

for i in range(len(lst)):
    for j in range(len(lst)-i-1):
        if lst[j] > lst[j+1]:
            lst[j],lst[j+1] = lst[j+1],lst[j]



print(lst)



a = 33.543

print(f"a = {a :.1f}")