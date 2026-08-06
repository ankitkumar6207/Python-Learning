# Choose one element as a pivot.
# Move smaller elements to the left.
# Move larger elements to the right.
def quick_sort(arr):

    if len(arr) <= 1:

        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]

    middle = [x for x in arr if x == pivot]

    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


numbers = [5, 3, 8, 4, 2]

print(quick_sort(numbers))


# 5 3 8 4 2

# Pivot = 8

# Left

# 5 3 4 2

# Right

# None

# Sort Left

# ↓

# 2 3 4 5