# Binary Search only works on a sorted array.
# Instead of checking every element, it checks the middle element.
# If the target is smaller → search left half.
# If larger → search right half.
# Repeat until found.

numbers = [2, 4, 6, 8, 10, 12, 14, 16, 18]
target = 12
left = 0
right = len(numbers) - 1

while left <= right:

    mid = (left + right) // 2

    if numbers[mid] == target:

        print(f"Found at index {mid}")
        break
    elif target < numbers[mid]:

        right = mid - 1

    else:

        left = mid + 1

# Found at index 5

# Recursive binary search 
def binary_search(arr, left, right, target):
    if left > right:

        return -1

    mid = (left + right) // 2

    if arr[mid] == target:

        return mid

    elif target < arr[mid]:

        return binary_search(arr, left, mid - 1, target)

    else:

        return binary_search(arr, mid + 1, right, target)


numbers = [2, 4, 6, 8, 10, 12, 14]

index = binary_search(numbers, 0, len(numbers)-1, 12)

print(index)


# Linear Search vs Binary Search
# Feature	                   Linear Search	      Binary Search
# Array must be sorted?	      ❌ No	             ✅ Yes
# Checks	                     One by one	           Middle element
# Best Case	                     O(1)	             O(1)
# Average Case	                  O(n)	           O(log n)
# Worst Case	                   O(n)	            O(log n)



# Which one should I use?

# Use Linear Search
#     Small datasets.
#     Data is not sorted.
#     Simplicity is more important than speed.

# Use Binary Search
#     Data is already sorted.
#     Dataset is large.
#     Fast searching is required.