# 1. No copy (assignment)

list1 = [10, 20, [30, 40]]
list2 = list1
list2[0] = 100
print(list1)
print(list2)
#  Both variables point to the same object.


# 2. Shallow copy
# A shallow copy creates a new outer object, but the nested objects are still shared.

import copy
list1 = [10, 20, [30, 40]]
list2 = copy.copy(list1)
list2[0] = 100

print(list1)
print(list2)
# it will not reflect in list1 because the outer object is copied but the inner object is still shared.

list2[2][0] = 300
print(list1)
print(list2)

# 2. deep copy 
# A deep copy creates completely independent copies, including nested objects.
import copy
list1 = [10, 20, [30, 40]]
list2 = copy.deepcopy(list1)
list2[2][0] = 300

print(list1)
print(list2)


