# Sort the list one element at a time, just like arranging playing cards in your hand.

numbers = [5, 3, 8, 4, 2]

for i in range(1, len(numbers)):

    key = numbers[i]

    j = i - 1

    while j >= 0 and numbers[j] > key:

        numbers[j + 1] = numbers[j]

        j -= 1

    numbers[j + 1] = key

print(numbers)

# 5

# Take 3

# 5 > 3

# Move 5

# 3 5