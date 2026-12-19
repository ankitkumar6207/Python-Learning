#1. List of Strings (Space-Separated)
# User enters: apple banana cherry
user_list = input("Enter items separated by spaces: ").split()
print(user_list)  
# Output: ['apple', 'banana', 'cherry']


#2. List Separated by Commas
# User enters: red,blue,green
color_list = input("Enter colors separated by commas: ").split(",")
print(color_list)  
# Output: ['red', 'blue', 'green']


#3.Taking Input One-by-One (Using a Loop)
n = int(input("How many items do you want to add? "))
my_list = []
for i in range(n):
    item = input(f"Enter element {i+1}: ")
    my_list.append(item)
print(my_list)

#4.Using map()
# User enters: 4 5 6
num_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
print(num_list)  
# Output: [4, 5, 6]



#5.Using List Comprehension (Recommended
# User enters: 10 20 30
num_list = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
print(num_list)  
# Output: [10, 20, 30]