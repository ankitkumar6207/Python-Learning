# Start from the first element and check one by one until you find the target.

numbers = [5, 8, 2, 10, 7]
target = 10
found = False

for i in range(len(numbers)):
    if numbers[i] == target:
        print(f"Found at index {i}")
        found = True
        break

if not found:
    print("Element not found")


# Best	Average	Worst
# O(1)	O(n)	O(n)


    


