#creating a list out of a word 
lc=list(letter for letter in 'word')
lc2 = [letter for letter in 'hello']
print(lc )


# [ What
#   for Whom
#   if Condition ]

numbers =[1,2,3,4,5,7]
print([i*i for i in numbers if i%2==0])
# "Return the square of i for every i in numbers if i is even."


li_com = [ x+1 for x in range(1,100) if x%2 != 0]
print("Increased by one:", li_com)

set_com = { x*2+1 for x in li_com}
print("Set Comprehension multiply by 2 and add one:" , set_com)

dic_com = {x:x**2 for x in range(1,20) if x%2 == 0}
print("Square of even numbers:",dic_com)



words = ['Python programming', 'Data Engineering', 'Data Analysis', 'Cloud Computing']
new_words = [word for item in words for word in item.split()]
print("List:- ", new_words)
print()



# Set comprehension
first_letter = {word[0] for item in words for word in item.split()}
print("Set:- ", first_letter)

# Dictionary
lst = list(range(1,11))
result = {odd : even for odd,even in zip(lst[::2],lst[1::2])}
print(result)


result = {lst[i]: lst[i+1] for i in range(0, len(lst), 2)}

odd = sorted([x for x in lst if x % 2 != 0])
even = sorted([x for x in lst if x % 2 == 0])
result = {o: e for o, e in zip(odd, even)}
print(result)



char_count_dict = {
    word : {ch : word.count(ch) for ch in set(word)} for word in words
}

print("Dictionary:-- ", char_count_dict)


print(list(map(square_cube,[2,3,4,5])))




print('=================#for loop & if ==================')
for i in range(10):
    if i%2==0:
        print(i)
    else :
        pass
print('=================#function,if & filter.==================')
def even_check(num):
	if num%2==0:
		return True
	else :
		return False
numbers=list(range(10))
print(list(filter(even_check,numbers)) )  
   
print('================#filter & lambda===================')
list(filter(lambda num : num%2==0,numbers))           #gives o/p [0,2,4,6,8]



result = [(i,j) for i in range(3) for j in range(3)]
print(result)


# flatten a 2d list 
matrix = [
    [1,2],
    [3,4],
    [5,6]
]

result = [num for row in matrix for num in row]
print(result)

# nested list comprehension 
matrix = [[0 for j in range(3)] for i in range(3)]
print(matrix)

#multiple condition 
numbers = range(1,21)
result = [i for i in numbers if i%2==0 and i>10]
print(result)


# function in list comprehension 
def square(x):
    return x*x
numbers = [1,2,3,4]
result = [square(i) for i in numbers]
print(result)

#dictionary to list 
student = {
    "Ankit":85,
    "Rahul":70,
    "Amit":90
}
result = [(name,marks) for name,marks in student.items() if marks>80]
print(result)



#using enumerator 
names = ["Ankit","Rahul","Amit"]
result = [(index,name) for index,name in enumerate(names)]
print(result)

# [(0,'Ankit'),
#  (1,'Rahul'),
#  (2,'Amit')]


names = ["Ankit","Rahul","Amit"]
marks = [90,85,80]
result = [(name,mark) for name,mark in zip(names,marks)]
print(result)


result = [i*i for i in range(1000000)] 
result = (i*i for i in range(1000000))
# [] → List Comprehension
# () → Generator Expression


[i*i for i in numbers]
map(lambda x:x*x,numbers)
# List comprehension is generally more Pythonic and easier to read, while map() can be useful when applying an existing function.

