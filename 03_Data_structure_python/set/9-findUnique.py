# 10. Find Unique Elements from Multiple Lists
a=[1,2,3]
b=[2,3,4]
c=[3,4,5]

{1,5}


a=[1,2,3]
b=[2,3,4]
c=[3,4,5]

all_nums=a+b+c

result=[]

for i in set(all_nums):
    if all_nums.count(i)==1:
        result.append(i)

print(result)

# without set 
a=[1,2,3]
b=[2,3,4]
c=[3,4,5]

all_nums=a+b+c

result=[]

for i in all_nums:

    count=0

    for j in all_nums:
        if i==j:
            count+=1

    if count==1 and i not in result:
        result.append(i)

print(result)



# Operation	  Symbol	Method
# Union	         |	union()
# Intersection	&	intersection()
# Difference	-	difference()
# Symmetric Difference	^	symmetric_difference()
# Subset	—	        issubset()
# Superset	—	      issuperset()
# Disjoint	—	      isdisjoint()