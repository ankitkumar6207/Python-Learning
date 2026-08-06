
# Compare two adjacent elements.
# If the left one is greater, swap them.
# The largest element "bubbles" to the end after each pass.

numbers = [5, 3, 8, 4, 2]

n = len(numbers)
for i in range(n):
    for j in range(n - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
print(numbers)