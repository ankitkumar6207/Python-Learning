# Generated from: DA_TCS_D1_916ww (1).ipynb
# Converted at: 2026-07-11T04:30:21.981Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

Day 1

Agenda of the course-Data Engineer
python intro
variables, id(), type()
Basic data types : 
    1.Numeric   : 	integer (positive, negative, binary, octal, hexa )           
    2.float          
    3.complex	
    4.Boolean 
    5.String
print() - 
    1.Print data as it is
    2.Print along with variables using string formating methods
        string formating 
        Coma method		 print('hello ',a)
        +				 print('hello '+a) #str() required when using string & integer 
        % 				 print('hello '%(a))
        .format			 print('hello {:s}'.format(a))
        F string		 print(f'hello {a}’)
    3.Escape Sequence    #\t    \n     \\    \'    \"
input() :  1.strings : input()
           2.float   : float(input())
           3.intger  : int(input())
           4.complex : complex(input)())
           5.boolean :bool(input())
string data type : operators
                   functions ( capitalize(), title(), upper(), lower(), index() , find()  )
List : functions( append() , extend() , insert() , remove(), )
Dictionary : functions ( len() , max() , min(), del , pop(), clear )
Sets : functions ( add() ,  update(), clear(), copy(), discard() remove() )
       set operations : union , intersection , difference , symmetric difference 
       frozen set
       shallow copy & deep copy
control statements are combination of
    1.Conditional statements		
    2.Looping statements(iterative)
    3.Loop Control : break , continue , pass

Files 
    to open already existing file - open("foo.txt")     
    to create file : fp= open("foo.txt", "w+")
    to read fp.read()
    to write fp.write('kjklsfjks')
    fp.seek(0)
    fp.readline()
    fp.readlines()  
    fp.close()
        
    
                               



Purpose/Agenda of this course
Data Engineer : ETL (Extract Transform Load)
To perform ETL , there are 2 ways
1.Tools ( Talend , Informatica etc ... which is drag & drop buttons)
2.Coding languange : Python , etc

What all concepts a data engineer should know to perform ETL
1.Python or coding language
2.Tools 
3.Database : MySQL, MongoDB, SQLite etc
4.API : Basics of web development : Frameworks ( django, Flask , Fast API )



5.Cloud
6.Git
7.DevOps


Python 



import this

PEDMAS - BODMAS (Precendence rule while evaulating expressions)
print " hello"

import keyword
keyword.kwlist

employee_name='ankit'

id(employee_name)

type(employee_name)

Build in -predefined already given by computer
user defined

built in functions : print() str()   sort()

company='TCS'
salary=50000
print(f'i am working in {company} & earn {salary}')

print('i am working in %s & earn %d'%(company,salary))

print('hello i am from TCS')

company='Edureka'
print(f'hello i am from {company}')

Print using :  a='asma'

Coma method		 print('hello ',a)
+				 print('hello '+a) #str() required when using string & integer 
% 				 print('hello '%(a))
.format			 print('hello {:s}'.format(a))
F string		 print(f'hello {a}’)

Output: hello asma

name=input('enter your name')

name

int(input())

Task is write a python script with print statment which has all built in data types using f string method by taking input from user
1.Numeric   : 	integer (positive, negative, binary, octal, hexa )           
2.float          
3.complex	
4.Boolean 
5.String


pi = int(input("Enter a positive integer: "))
ni = int(input("Enter a negative integer: "))
bn = int(input("Enter a binary number: "), 2)
on = int(input("Enter an octal number: "), 8)
hn = int(input("Enter a hexadecimal number: "), 16)
f = float(input("Enter a float value: "))
r = float(input("Enter real part: "))
i = float(input("Enter imaginary part: "))
c = complex(r, i)
b = input("Enter Boolean value (True/False): ").lower() == "true"
s = input("Enter a string: ")

print(f"\nPositive Integer : {pi}")
print(f"Negative Integer : {ni}")
print(f"Binary Number    : {bn}")
print(f"Octal Number     : {on}")
print(f"Hexadecimal Num  : {hn}")
print(f"Float Value      : {f}")
print(f"Complex Number   : {c}")
print(f"Boolean Value    : {b}")
print(f"String Value     : {s}")

#complex number
com = complex(input("enter a complex number"))
print(f" complex number is {com}")

#boolean value
val = bool(input("enter boolean values"))
print(f" boolean value is {val}")

city='bangalore is a beautiful city'
city[3:7]

'g' in city

city[-5:-1]



string oeprators : +    *     []    [:]   in     not in 

String functions to process strings
1.capitalize()		2.upper()  
3.Lower			    4.title()
5.find()			6.index()
7.count()			8.isalpha()
9.isdigit()		    10.islower()
11.isupper()


a = "Priyanka"
capital=a.capitalize()
up=a.upper()
low=a.lower()
titl=a.title()
fin=a.find("P")
ind=a.index("P")
cou=a.count("a")
alp=a.isalpha()
isdig=a.isdigit()
islow=a.islower()
isup=a.isupper()
print(f"{capital}, {up}, {low}, {titl}, {fin}, {ind}, {cou} {alp}, {isdig}, {islow}, {isup}")

s = input("Enter String : ")
print(f" Capitalize string is : {s.capitalize()}")
print(f" Upper string is : {s.upper()}")
print(f" Lower string is : {s.lower()}")
print(f" Title string is : {s.title()}")
print(f" Find string is : {s.find('is')}")
print(f" Index of  S is : {s.index('g')}")
print(f" count of variable: {s.count('k')}")
print(f" isalpha : {s.isalpha()}")
print(f" Find Digit : {s.isdigit()}")
print(f" Find string type : {s.islower()}")
print(f"Find  string type  : {s.isupper()}")

s = input("Enter String : ")
print(f" Find string is : {s.find('is')}")

s = input("Enter String : ")
print(f" Find string is : {s.index('is')}")

print('i am from banglaore')
s = input("Enter String : ")
print(f" Find string is : {s.find('is')}") #proceed the code execution flow smoothly irrespective of string being found or not
print('this is very important data')

print('i am from banglaore')
s = input("Enter String : ")
print(f" Find string is : {s.index('is')}")  #only if string is found you proceed else dont proceed with rest of code
print('this is very important data')

city.capitalize()

#Escape Sequences:
#\t    \n     \\    \'    \"
print('it is banglaore\'s restaurant')

o=None

#Data structures :
employeeL=['rohit',21,50000,2004,2026,False,3.7] #instead of using 6 different variables for 6 different datas am giving one single variable

employeeL 

employeeL[0]

employeeL[0]='varun'

employeeL

employeeT=('rohit',21,50000,2004,2026,False,3.7)

employeeT

employeeT[0]='varun'

employeeT

1.Tuples are faster
2.()  []
3.tuples are immutable & lists are mutable
4.by default data structures are considered as tuples

employeeT='rohit',21,50000,2004,2026,False,3.7

employeeT

#Sets
st={'hello',44,2.3,'hello',9+2j}
print(st)

#list
lt=['hello',44,2.3,'hello',9+2j]
print(lt)
#tuples
tp=('hello',44,2.3,'hello',9+2j)
print(tp)
#Sets
st={'hello',44,2.3,'hello',9+2j}
print(st)

lt=[     [1,2,3],    [4,5,[6,7,8,[9,10,11,12,13]]]      ]
lt[1][2][3][4]

lt=[[1,2,3],[4,5,[6,7,8,[9,10,11,12,13]]]]
len(lt)

tp=['ankit','akaash','rohit','vaishali','as']

len(tp)

max(tp)

min(tp)

lta=['hello',44,2.3,'hello',9+2j]
at=['hi',5]
lta.append(at)

lta

lte=['hello',44,2.3,'hello',9+2j]
lte.extend(at)

lte

city
print(list(city))

print(set(city))

dt={'first':'RCB',2:'MI',3:'CSK'}

dt['first']

len(dt)

dt={'first':'RCB',2:'MI',3:'CSK',3:'kkr'}

dt

dt={'first':'RCB',2:'MI',3:'CSK',4:'CSK'}

dt

data={1:'MI',2:'RCB',3:'KKR',4:'GT'}
print(len(data))
print(max(data))
print(min(data))
print(max(data.values()))
print(min(data.values()))
del data[3]
print(data)
data.pop(4)
print(data)
data.clear()
print(data)

st={'hello',44,2.3,'hello',9+2j}
st

st.remove('hello')
print(st)

st.remove('java')

st.discard(44)
print(st)
st.discard('java')


st1={1,2,3,4}
st2={4,5,6,7,8}
st1.union(st2)

st1.intersection(st2)

st1&st2

st1.add('wipro')
print(st1)

st3=frozenset(st1)
st3

st3.add(76)

#shallow copy - here both will share same memory location
st1={'c++','java','python'}
st2=st1
print(st1)
print(st2)
st1.add('.net')
print(st1)
print(st2)

#deep copy-each will have its own memory location
st1={'c++','java','python'}
st2=st1.copy()
print(st1)
print(st2)
st1.add('.net')
print(st1)
print(st2)


#shallow copy - here both will share same memory location
import copy
st1={'c++','java','python'}
st2=copy.copy(st1)
print(st1)
print(st2)
st1.add('.net')
print(st1)
print(st2)

#deep copy - here both will have their own memory location
st1={'c++','java','python'}
st2=copy.deepcopy(st1)
print(st1)
print(st2)
st1.add('.net')
print(st1)
print(st2)

#import 

mask=int(input('enter the price'))
if mask<50:
    print(' i will buy the mask')
elif mask >50 and mask< 60:
    print('i will
else:
    print(' i will not buy')

elif mask >= 50 or mask<60:
elif mask is in range(50,60):


mask=int(input('enter the price'))
if mask<50:
    print(' i will buy ')
elif 50 <= mask < 60:
    print('i will buy later')
else:
    print(' i will not buy')

task - design calculator using if elif else
task - choose any scenario where the code contains all logical & comparison operators

num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))
if operator == '+':
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")
elif operator == '-':
    result = num1 - num2
    print(f"Result: {num1} - {num2} = {result}")
elif operator == '*':
    result = num1 * num2
    print(f"Result: {num1} * {num2} = {result}")
elif operator == '/':
    if num2 == 0:
        print("Division by zero is not allowed.")
    else:
        result = num1 / num2
        print(f"Result: {num1} / {num2} = {result}")
else:
    print("Invalid operator, Please use +, -, *, or /.")

a=int(input("enter a value in integers"))
b=int(input("enter a value in integers"))
c=input("enter a action want to perform")

if c=='+':
    return a+b
elif c=='-':
    return a-b
elif c=='*':
    return a*b
elif c=='/':
    return a/b
else:
     return 'pls enter valid operands'

#For Loop
for i in range(1,11):
    print('i am from TCS ', i)

above for loop was done for integers using range to give count 
now try for loop using string, list, tuple, dictionary, set

#eval
x='print(55)'

eval(x) #dont blindly print, instead evaluate the expression & if found meaningful/python statement print accrodingly

print(x)

task - Take user input using eval for 
List
Tuple
Dictionary
Set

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

#6.eval
# Accepting a list directly from the user
user_list = eval(input("Enter a list : "))
print("The entered list is:", user_list)
print("The data type is:", type(user_list))

list1 =eval(input("enter a list"))
print(list1)
tuple1=eval(input("enter a tuple"))
print(tuple1)
dict1=eval(input("enter a dictionary"))
print(dict1)
set1=eval(input("enter a set"))
print(set1)

l=input('enter list')

l

list(l)

for i in range(1,5):
    for j in range(1,7):
        print('*')

for i in range(1,5):  #outer loop for vertical count
   for j in range(i): #inner loop for horizontal count
      print("*", end = "")
   print()

for i in range(1, 5):
   for j in range(5-i):
      print(" ", end = "")
   
   for k in range (i):
     print("* ", end = "")
 
   print()

a=10
while a>0:
    print('i am working for BOA Project ',a)
    a=a-1

for i in range(1,10):
    if i==5:
       print(i)
       break
for i in range(1,10):
     if i == 5:
         print(i)
         continue

students = ["S1", "S2", "S3","S4","S5","S6","S7"]
for student in students:
    if student == "S4":
        print(f"Reached {student}, Stopping laptop distribution.")
        break
    print(f"Laptop distributed to{student}")
for student in students:
    if student == "S4":
        print(f"Reached {student}, Stopping laptop distribution.")
        continue
    print(f"Laptop distributed to{student}")

for i in range(1,5):
    pass

num=int(input('enter your number'))
match num:
    case 1:
        print('one')
    case 2:
        print('two')
    case _:
        print('invalid')




fp=open('task1.txt','w+')

fp.write('hello welcome to python course')

fp.close()

fp=open('task1.txt')
fp.read()

fp.read()

fp.seek(0)

fp.readline()

fp.readline()

fp.readline()

fp.close()

fp=open('task1.txt')
fp.readlines()

fp.read()

fp.tell()

fp.seek(0)

fp.readline()

fp.tell()

fp=open('tcs1.txt','w+')

fp.close()

import os
os.path.exists("tcs1.txt")

os.remove('tcs1.txt')

hello welcome to python course
hope you are understanding the concepts
any concerns
please let me know

fp=open('task1.txt','w+')

fp.close()

fp=open('task1.txt','a+')

fp.write('\n today is day2 & we will cover oops')

fp.close()

os.getcwd()

print('hello \n TCS')

print(r'hello \n TCS')

with open('task1.txt',mode='a+') as f:
    f.write('created new file')


