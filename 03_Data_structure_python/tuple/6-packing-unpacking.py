t = 1,2,3

print(type(t))
a,b,c = (10,20,30)

print(a)
print(b)
print(c)

a,*b,c = (1,2,3,4,5)

print(a)
print(b)
print(c)

# tuples can be the keys of dictionary because 
# Because tuples are immutable and therefore hashable (provided all their elements are hashable).