#Find missing number
[1,2,3,5]
4 

lst = [1,2,3,5]

n = len(lst)+1

expected = n*(n+1)//2

actual = 0

for i in lst:
    actual += i

print(expected-actual)

#M2 using set
lst = [1,2,3,5]

for i in range(1,max(lst)+1):

    if i not in lst:
        print(i) 