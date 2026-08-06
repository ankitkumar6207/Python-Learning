# Find the smallest element and put it at the beginning.
# i'll iterate through loop and find the smallest element then swap from first element 
numbers = [5, 3, 8, 4, 2]

n = len(numbers)
for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if numbers[j] < numbers[min_index]:

            min_index = j

    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

print(numbers)

# 5 3 8 4 2
# Smallest = 2
# Swap
# 2 3 8 4 5

num = len(numbers)
for i in range(num):
    min_index = i 
    for j in range(i+1,num):
        if numbers[j]<numbers[min_index]:
            min_index = j
        numbers[i],numbers[min_index] = numbers[min_index],numbers[i]
