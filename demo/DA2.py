

python file 2 

# Generated from: DA_TCS_D2_nr66a.ipynb
# Converted at: 2026-07-11T04:30:40.374Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

Functions
    1.direct & indirect user defined functions
    2.default arguments
    3.keyword arguments
    4.local, global, globals()
    5.recursive funcitons
    6.Nested functions
    7.built in functions/modules

Modules
    1.Built in modules : OS, Random, Math
    2.User Defined modules 

Regular expression 
    search()
    
Higeher order functions
    Decorator, Generator

OOPS
    Objects, class, constructor, destructor, inheritance & diff types, MRO, instance variable,class variable,static variable. 
    class method, static method, instance method
    overriding, overloading, abstract method,Monkey Patching

def tcs():
    print('we are doing python course')

tcs()

def tcs(topic):
    print(f'we are doing {topic} course')

tcs('database') #direct

subject=input('what are you learning')

tcs(subject) #indirect

#subject is actual argument/parameter which is mentioned in funciton call
#topic is formal argument/parameter which is mentioned in funciton definition

#default arguments comes in function definition
def company(c1,c2,c3,c4='tcs'):    #function definition with parameters/arguments
    print(f'welcome to {c1} , {c2} ,{c3},{c4}')
    return

company('wipro','ust','GE')

def laptop(brand,amt):
	print(f'I have {brand} laptop & amt is {amt}  !')
	return
laptop(50000,'HP') 

#key word arguments comes in function call
def laptop(brand,amt):
	print(f'I have {brand} laptop & amt is {amt}  !')
	return
laptop(amt=50000,brand='HP') 

price=400000
#brand='DELL'

def laptop():
    #brand='HP'
    print(f'am using {brand} laptop')
    
print(f'my company gave me {brand} laptop')
laptop()

mobile='apple'  #global
def device():
    global mobile  #by using global, even the local variable becomes global 
    mobile='vivo'
    print(f'am using {mobile} phone')
print(f'i created flyer using {mobile} phone')
device()
print(f'i created flyer using {mobile} phone')

mobile='apple'  #global
def device():
    globals()['mobile']='samsung' #public or global variable
    mobile='vivo' #local variable accessible only to function a()
    print(f'am using {mobile} phone')
    print(f'am using {globals()['mobile']} phone')
print(f'i created flyer using {mobile} phone')
device()
print(f'i created flyer using {mobile} phone')
#print(globals())

#print(globals())

#Nested functions
import math
#global
city='india'
def greet():
#enclosing
    #city='karnataka'
    def hello():
        #local
        #city='bangalore'
        print(f'i am in {city}')
        print(math.pi)
    hello()


greet()  #Through greet i am calling hello() which is inner function

math.e

#Recursive Function
def factorial(n=0):
    """Calculates the factorial of a non-negative integer  """
    # Base case: if n is 0, the factorial is 1
    if n == 0:
        return 1
    # Recursive case: multiply n by the factorial of n-1
    else:
        return n * factorial(n-1)

factorial(4) #4*3*2*1

#task - use recursive function with ur own scenario

'''
def countdown(n):
    if n==0:
        print("party starts")
    print(n)
    countdown(n-1)
countdown(5)
'''
#RecursionError: maximum recursion depth exceeded

def countdown(n=10):
    if n ==0:
        print("Happy New year!")
        return
    print(n)
    countdown(n-1)
countdown()

def elevator(floor):
    if floor==0:
        print("Ground Floor")
        return 0
    print(f"elevator at {floor} floor")
    elevator(floor-1)
elevator(3)

def sumNum(n=0):
    if n == 0:
        return 0
    else:
        return n + sumNum(n-1)
print("sum of numbers is",sumNum(2))

#Built in modules
#1.OS
import os
os.mkdir('tcsPython')
os.listdir()
os.getcwd()
os.chdir('C:\\Users\\umme asma\\Desktop\\Practice\\TCS6JUNE2026')
os.getcwd()
os.rmdir('C:\\Users\\umme asma\\Desktop\\Practice\\TCS6JUNE2026\\pythonDataEngineerTCS\\tcsPython')

#2.random
import random
random.randrange(1,6)


random.choice(['ankit','akash','gurumurthy','vaishali','muskaan'])

team1=['ankit','akash','gurumurthy','vaishali','muskaan']
print(team1)
random.shuffle(team1)
print(team1)

Task
choose a person, choose challenge for that person
output should be
ankit has to perform mimcry
same person & challenge should not be repeated.
import random
team=['ankit','vaishali','muskaan','gurumoorthy','akash']
dit={1:'singing',2:'Dancing',3:'Mimcry'}
for i in range(len(team)):
    person=random.choice(team)
    team.remove(person)
    task=random.randrange(1,3)
    print(f"{person} has to do {dit[task]}")

Task :
write tables of any given number using randrange
4*1=4
4*2=8

given start & stop

team=['ankit','vaishali','muskaan','gurumoorthy','akash']
dit={1:'singing',2:'Dancing',3:'Mimcry'}
for i in range(len(team)):
    person=random.choice(team)
    team.remove(person)
    task=random.randrange(1,3)
    print(f"{person} has to do {dit[task]}")

import random
num = random.randrange(1, 11)
for i in range(1, 11):
    print(f"{num} * {i} = {num * i}")

import random
num = random.randrange(1,50)
print(f"Table of {num}:\n")
for i in range(1, 5):
    print(f"{num} x {i} = {num * i}")
#SyntaxError: invalid non-printable character U+00A0

import math
math.ceil(9.2)

math.floor(9.7)

math.radians(180)    #converting 180 degrees to radians

math.degrees(math.pi) #converting radians to degrees 


math.tan(math.radians(30))

math.sin(math.radians(30))

math.cos(math.radians(30))

...................................
math.sqrt(81)

9*9

math.pow(2,8)

math.log(10)

math.log10(12)

math.exp(2)
7.38905609893065

math.e**2
7.3890560989306495


#User Defined Modules
import voter   #from voter import * 
voter.voterC()

import os
os.getcwd()

os.chdir('C:\\Users\\umme asma\\Desktop\\Practice\\TCS6JUNE2026\\pythonDataEngineerTCS')

from voter import voterC   #to make ur imports specific

voter.interview()

voterC()

interview()

#Regular Expression
'Rain' in 'train'

text="the agent's phone  number is 789-323-3234. Call soon!"
'phone' in text

import re
Pattern  = 'tcs'
re.search(Pattern,text)

a=re.search(Pattern,text)
print(a)
if a==None:
    print('string not found')

text="the agent's phone  number is 789-323-3234. Call soon! to the phone number. hope you have my phone number"
Pattern='number'
match=re.search(Pattern,text)  #storing in variable
print(match)
print(match.span())
print(match.start())
print(match.end())

match1=re.findall(Pattern,text) 
print(match1)

match1=re.findall(Pattern,text) 
len(match1)

for match2 in re.finditer(Pattern,text):
	print(match2)

import re
def data(id1):
    e_id = "[a-zA-Z0-9]+@[a-zA-Z0-9]+.[a-z]"            #"[a-zA-Z0-9]+@[a-zA-Z0-9]+\\.[a-z]"
    if re.match(e_id,id1):
        return True
    return False
s=input("enter email id:")
print(data(s))
#giving true for asma@gmai3l.com1. check

document=abc.txt
'asma@gmail.com' in document
#task for you is write a .txt file & enter some email ids & phone numbers along with some other data. 
then use regular expression only to extract email ids & phone numbers(minimum 5 email ids & 5 phone numbers)
mageshwara
harshita
jana chandra

f=open('data.txt','w')
f.write('Bharath,bharath@gmail.com,8688468415\n')
f.write('Prerana,prerana@gmail.com,8643792457\n')
f.write('Vasavi,vasavi@gmail.com,9562783567\n')
f.write('teja,teja@gmail.com,8790265379\n')
f.write('naresh,naresh@gmail.com,8675289064')
f.close()
f=open('data.txt','r')
data=f.read()
f.close()
import re
emails=re.findall("[a-z0-9]+@+[a-z]+.[a-z]{2,}",data)
for i in emails:
    print(i)
numbers=re.findall(r"[7-9]\d{9}",data)
for i in numbers:
    print(i)

Higher Order Functions



#1.assigning 1 function to other just like assigning variables
def hello():
    return "World!"



greet = hello
print(greet())
print(greet)  #calling function w/t paranthesis returns only address. with () returns data
print(hello)

del hello
print(greet()) #prints world 
print(hello()) #throws error

#2.calling one function within other function
def parents(age):
    print(' parent are coming!')
    def grandparents():  
        return ' Here the grandparents() are coming!'
    def kids():    #inner funciton cannot be called outside directly. it has to be called only through outermost function
        return ' Here the kids() are coming'
    #print(" i am going to return a function !")
    if age>=90:
        return grandparents()
    else:
        return kids()
parents(50)

#3.Passing Function as an argument just like how we pass variables as arguments
def java_func():
	return 'java code runing throug python function here'
    
def python_func(other_language):
	print('python code runs here!')
	print(other_language())
     

python_func(java_func)

#4.Now let us design a manual decorator without using @ by combining above 3 concepts
def new_decorator(old_house):       #new items
	def wrap_func():
		print("some extra code, before the original function,yet to be renovated") #print1
		old_house()
		print("some extra code, after the original function & its renovated") #print4
	return wrap_func		#returning function like variables

    
def func_needs_decoration():     #old house
	print("i want to be decorated:!")       #print2
	print("yes i finished my work") 

decorated_func = new_decorator(func_needs_decoration)	
decorated_func()

#5.using @ as decorator, if not commented it means the funciton is on & if commented it is off
#main purpose for decorator is utilize to already existing function w/t writing from scratch.

def new_decorator(original_func):   #this funciton is written by navya in f1.py with global scope
    def wrap_func():
        print("some extra code, before the original function,yet to be renovated")
        original_func()
        print("some extra code, after the original function & its renovated")
    return wrap_func  

@new_decorator	#this adds functionality of new_decorator(original func),if v dont want v can just comment this
def func_needs_decorator():
	print("i want to be decorated:!")
	print("yes i finished my work")

func_needs_decorator() #here we are not using extra variable/fn decorated_func()

def uppercase(func):
    def wrapper():
        return func().upper()
    return wrapper
    
@uppercase
def message():
    return "hello world"
print(message())

def login_required(func):
     def wrapper(username, password):
          if username == "admin" and password= = "9768":
               print("Login successful")
               func(username, password)
         else:
               print("Invalid login")
      return wrapper

@login_required
def dashboard(username, password):
     print("Welcome to dashboard")
username = input("Enter username: ")
password = input("Enter password: ")

dashboard(username, password)

'''
In Python, when multiple decorators are applied to a single function, the sequence of application and execution follows a specific, consistent order: they are applied from bottom to top (closest to the function) during definition, and executed from top to bottom (outermost to innermost) when the function is called.
1. Application/Evaluation Order (Bottom-Up)
2. Execution Order (Top-Down)
3.Returning is again Bottom-up
'''
def lighting(func):
    def wrapper():
        print('lighting intialized')
        #print('transaction intialized')
        func()
        print('lighting completed')
    return wrapper

def food(func):
    def wrapper():
        print('food intialized')
        #print('transaction intialized')
        func()
        print('food completed')
    return wrapper

def flowers(func):
    def wrapper():
        print('flowers intialized')
        #print('transaction intialized')
        func()
        print('flowers completed')
    return wrapper

def music(func):
    def wrapper():
        print('music intialized')
        #print('transaction intialized')
        func()
        print('music completed')
    return wrapper
    
@food           #gets called 1st to initialize but gets completed in last as follows stack approach. FIFO-First in first out
@flowers
@music
@lighting
def old_house():
    print('--executing all steps of lighting')

old_house()

'''
here food decorator gets called first & now in food decorator, food initialized is printed & next is old_house() is called
. now control comes to old_house(). but here instead of getting inside it realizes flowers decorator is in queue
so it goes & serves flower decorator.
if i dont give wrapper inside food/flower etc decorator then it means am calling flower decorator but not handing over my house
'''

#9.Generator
#1.generate all at a time & print all at a time
print("normal way of creating/generating & storing values all at a time & also printing all at a time")
def create_cubes(n):
	result=[]			#here everything is getting stored/accumulated & hence memory size also is increased
	for x in range(n):
		result.append(x**3)
	return result
for x in create_cubes(10):	        #or instead of for loop, just call create_cubes(10) in o/p 
	print(x)
print('=========================================================================================================')

#2.generate one at a time but  print all at a time(using yield)
print("generating values one at a time using yield keyword but printing all at a time")
def create_cubes(): 
	for x in range(10):
		yield x**3       #this will generate values as v need, instead of storing all values in memory
for x in create_cubes():
	print(x)

#3.generate one at a time also print one at a time ( yeild & next())

n=int(input('enter the value'))
def simple_gen():
	for x in range(n):
		yield x**3
g=simple_gen()
print(next(g))

print(next(g))
print(next(g))

print(next(g))

print(next(g))

print(next(g))

#4.iterator is anything that generates the same logic or process for more than one time
#generate all at a time but  print one at a time(iter() & next())
#Iter() & next() is used to generate & iterate through sequence . storing all at a time
#but print one by one when not using yield 
s='hello'
for letter in s:
	print(letter)

s_iter=iter(s)
next(s_iter)

next(s_iter)

next(s_iter)

next(s_iter)

Task: choose a scenario where you implement all above 4 methods 

#1
students=[]
def attendance():
    for i in range(1,6):
        students.append(f'student {i}')
    return students
print(attendance())
#2
def attendance():
    for i in range(1,6):
        yield f'student {i}'
print(list(attendance()))
#3
res=attendance()
print(next(res))
print(next(res))
print(next(res))
print(next(res))
#4
res=iter(students)
print(next(res))
print(next(res))
print(next(res))
print(next(res))

# 1. Generate all tickets at a time and print all at a time
def all_tickets():
    return ["Ticket 1", "Ticket 2", "Ticket 3", "Ticket 4"]

tickets = all_tickets()
print("1. All tickets at a time:")
print(tickets)

# 2. Generate one ticket at a time using yield

def ticket_generator():
    yield "Ticket 1"
    yield "Ticket 2"
    yield "Ticket 3"
    yield "Ticket 4"

print("\n2. Yield tickets :")

for ticket in ticket_generator():
    print(ticket)

#arun u
def wedding_invitation(available_seats): 
    number = available_seats
    while True:
        yield number  
        number -= 1  
counter = wedding_invitation(53) 
for guest in counter:
    if guest == 0:
        print("Sorry this wedding is occupied!")
        break
    print(f'Guest number {guest} you are welcomed!')

#ankit
def get_logs():
    logs = [
        "User Login",
        "File Uploaded",
        "Payment Success",
        "User Logout"
    ]
    return logs
all_logs = get_logs()
print(all_logs)
def log_generator():
    yield "User Login"
    yield "File Uploaded"
    yield "Payment Success"
    yield "User Logout"
logs = list(log_generator())
print(logs)
def log_generator():
    yield "User Login"
    yield "File Uploaded"
    yield "Payment Success"
    yield "User Logout"
for log in log_generator():
    print(log)
# real time example of using generator when we fetch the data from database
def transaction_generator():
    for txn in database_cursor:
        yield txn
for txn in transaction_generator():
    process(txn)

def generate_squares_1(n):
    return [x*x for x in range(1,n+1)]
    
print(generate_squares_1(5))
print("-"*50)
def generate_squares_2(n):
    for x in range(1, n+1):
        yield x*x
        
print([x for x in generate_squares_2(7)])
print("-"*50)
from random import randint as choosebetween
def random_day(n):
    for x in range(1, n+1):
        yield choosebetween(1,30)
        
day = random_day(5)
print(next(day),end=" ")
print(next(day),end=" ")
print(next(day),end=" ")
print(next(day),end=" ")
print()
print("-"*50)
def emailgenerator(n):
    return ["".join([chr(choosebetween(97,121)) for x in range(choosebetween(8,20))])+"@gmail.com" for y in range(n)]
    
mail = iter(emailgenerator(5))
print(next(mail))
print(next(mail))
print(next(mail))

print("Method 1")
marks = [85, 90, 78, 92, 88]
print(marks)
print("Method 2")
def student_marks():
    yield 85
    yield 90
    yield 78
    yield 92
    yield 88
print(list(student_marks()))
print("Method 3")
g = student_marks()
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print("Method 4")
marks = [85, 90, 78, 92, 88]
it = iter(marks)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))

#vaishali
import re
filename="act_data" # Large File
conn=sqlite.connect("sqllite.db")
def generator():
    with open(filename,"r+") as fp:
        yield fb.readline()
def cleanup(data):
    return re.sub("\s",'',data)
def store_into_db(data):
    #sql quires
    (name,age,act_no)=data.split(',')
    cur.execute(f"insert into account(name,age,act_no) value({name},{age},{act_no})")
    
    
for i in generator():
    cleanup(data)
    store_into_db(data) 
 conn.commit

Vaishali C 16:35
import random
def generate_id(n):
    output=[]
    for i in range(n):
        output.append(random.randrange(00000,99999))
    return output
    
#to generate 100 id card no for 100 emp
id_gen=iter(generate_id(100))
for i in range(100):
    id_no=next(id_gen)
    name,dob,dept=input("Enter name dob dept").strip().split()
    print(id_no,"" ,name , ' ', dob, " ",dept)

#OOPS Concpets

#Coding standards-if we dont follow it wont give error . but by following we make our code more professional
#basic class with self keyword

#creating one class but with multiple objects
class Mindteck:  #just like function without arguments & like hardcoding
    name='nida'    #data attributes/features
    age=25
    def display(self):  #methods . self is only in functions of classes. to signify it is referring to its own class atributes
        print(f'she is {self.name} and {self.age} years old')

obj=Mindteck()
obj.display()
#i can use self or any name but that does not go inline with the coding standards

obj1=Mindteck()
obj.display()



#class functions w/t self keyword
class Mindteck1:
    name='nida'    #data attributes/features
    age=25
    def display():  #methods
        print(f'she is {name} and {age} years old')

obj1=Mindteck1()
obj1.display()

#Constructors
class Person:
    def __init__(self,a='ravi',b='male'): #we cant access a & b outside . they should be referred as name & gender
        self.name=a	#a is formal & name is actual argument
        self.gender=b
        print(' i am magic ')

    def showinfo(self):
        print('name:',self.name)  #here self.name is like class variable where as a is local varaible of funciton init
        print('gender:',self.gender)

obj2=Person()
obj2.showinfo()
print('==================')
obj3=Person('nida','female')
obj3.showinfo()

Design a calculator using constructor & class

#vaishali
class Calculator:
    def __init__(self,a=20,b=10):
        self.a=a
        self.b=b
    def cus_add(self):
        return self.a+self.b
    def cus_sub(self):
        return self.a-self.b
    def cus_mul(self):
        return self.a*self.b
    def cus_pow(self):
        return self.a**self.b
    def cus_div(self):
        return self.a/self.b
        
calc=Calculator(100,50)
print(calc.cus_mul())

calc1=Calculator()
print(calc1.cus_pow())

 #bharat
class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def operator(self,sign):
        if sign=='+':
            return self.a+self.b
        elif sign=='-':
            return self.a-self.b
        elif sign=='*':
            return self.a*self.b
        elif sign=='/':
            return self.a//self.b
        
obj=calculator(4,6)
print(obj.operator('+'))

#Destructors are used to destroying the object’s state.
#memory leak/stack overflow/system crashing/ if dynamic memory allocation is not handled properly
class A(object): 
    def __init__(self): 
        self.str1 = 'PrepInsta'
        print('Object Created' , self.str1) 
    def __del__(self): #
        print('DEstructor is called Manually')
        #this will not be printed in JN as program has not ended.but when rerun it prints
    def show(self):
        print(f'using constructors & destructors {self.str1}')
        
ob1=A()   #Object Created PrepInsta
ob1.show()
del ob1



#del ob1  #either rerun same cell or use del ob1 to show how destructor is working in backend
#on the whole when you rerun it means new object is created-i,e for new comer employee we are freeing
#old employee space which is automatically taken care in python. destructor taking care of garbage collection
#after selcting those number of lines   shift + tab or ctrl+} to dedent
#after selcting those number of lines   tab  or ctrl+{ to indent

#Class variables & instance variables
#using self
class Employee:
    office_name = "Mindteck Private Limited"    #a variable that is declared outside all methods but within class is class variable  
                                           #Class variables can be shared across all objects but instance variables cannot be shared
    def __init__(self, name):
        self.name = name               #instance variable which is like a local variable
        print(self.name)

    def show(self):
        print(f'this is {self.name}')

a1=Employee('tcs')
a1.show()

emp1 = Employee("Ram")
print(emp1.office_name)

emp2=Employee('nida')
print(emp2.office_name)

emp=Employee('jyothi')
emp.show()



Employee.office_name='TCS'

emp3=Employee('gurumurthy')
print(emp2.office_name)
emp3.show()

emp4=Employee('vaishali')
print(emp4.office_name)
emp4.show()

class Person:
        counter=0
        def __init__(self,a='ravi',b='male'):
                self.name=a		
                self.gender=b
                Person.counter=Person.counter+1
            
        def showinfo(self):
            #this function without @classmethod can be called only with object not class name
                print('name:',self.name)
                print('gender:',self.gender)     
            
        @classmethod    
        #any method with decorator @classmethod becomes a class method
        def show_the_count(cls):  
                 #even if cls is written as clp it works its just a variable of calssmethod
            #this function with @classmethod can be called either with object/class name
                print('number of objects created so far:',cls.counter)
                print('my name is milestone')
Person.show_the_count()

Person.showinfo()

s1=Person()

s2=Person()

Person.show_the_count()

#MRO
# Python program to show the order in which methods are resolved
class Parent:
    def ust(self):
        print('In class Parent')    #eyes , nose
class Child:
    def ust(self):
        print('In class Child')    #lips , nose
# classes ordering
class GrandChild(Parent,Child):
    def __init__(self):
        print('Constructor')   # color, hieght  
ob = GrandChild()
# it prints the lookup order 
print(GrandChild.__mro__)
print(GrandChild.mro())

class Father:
    def show(self):
        print("Father")
class Mother:
    def show(self):
        print("Mother")
class Child(Father, Mother):
    pass
c = Child()
c.show()      
print(Child.mro())

class Camera:
    def click(self):
        print("Clicking photo")
        
    def info(self):
        print("Camera features - 50MP")
        
class MusicPlayer:
    def play(self):
        print("Playing Music")
        
    def info(self):
        print("Music player features - MP3")
        
class AndroidPhone(Camera, MusicPlayer):
    pass
 
class IOSPhone(MusicPlayer, Camera):
    pass
 
vivo = AndroidPhone()
apple = IOSPhone()

print(AndroidPhone.__mro__)
print(IOSPhone.mro())

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def start_engine(self):
        print("Starting engine...")

#derived class/child class
class Car(Vehicle):
    def __init__(self, make, model, year, num_doors):
        #super().__init__(make, model, year)
        self.num_doors = num_doors
    def drive(self):
        print(f' ')
        print("Driving the car...")

vehicle = Vehicle("Toyota", "Corolla", 2022)
vehicle.start_engine()  # prints "Starting engine..."

car = Car("Tesla", "Model S", 2021, 4)
car.start_engine()      # prints "Starting engine..."

class quadrilateral:
	def __init__(self,a,b,c,d):
		self.side1=a
		self.side2=b
		self.side3=c
		self.side4=d
	def perimeter(self):
		p=self.side1+self.side2+self.side3+self.side4
		print("perimeter=",p)

class rectangle(quadrilateral):
	def __init__(self,a,b,c=None,d=None):  #in p2 none not defined so no o/p	
		#super().__init__(a,b,c,d) #init method forwards its parameters to its constructor of base class
                                                #by using function called super(), declared in child class.  
		self.side3=self.side1
		self.side4=self.side2
class Rhombus(quadrilateral):
    def __init__(self,a,b=None,c=None,d=None):
        #super().__init__(a,b,c,d)
        self.side2 = self.side3 = self.side4=self.side1

r2 = rectangle(10,20)
r2.perimeter()

#arun venkatesh
class Parent:
    def ust(self):
        self.a = 10
        self.b = 20
class Child:
    def ust(self):
        self.c = 30
        self.b = 40
class GrandChild(Parent,Child):
    def abc(self):
        self.d = 50
        self.e = 60
gc = GrandChild()
gc.ust()
print(gc.b)   #inherits from parent not child so gives 20 instead of 40
print(GrandChild.mro()) #to avoid ambuiguity problem
#not passing parameters so super() is not required

class Camera:
    def init(self):
        print("Camera Initialized")
        
    def click(self):
        print("Clicking photo")
        
    def info(self):
        print("Camera features - 50MP")
        
class MusicPlayer:
    def init(self):
        print("Music Player Initialized")
    
    def play(self):
        print("Playing Music")
        
    def info(self):
        print("Music player features - MP3")
        
class AndroidPhone(Camera, MusicPlayer):
    def init(self, brand):
        super().__init__()
        self.brand = brand
        print(f"Androidphone - {self.brand} initialized")
        
    def make_call(self):
        print("Making call in Android Phone")
 
phone = AndroidPhone("Vivo")
phone.click()
phone.play()
phone.make_call()
phone.info()
print("MRO: ", AndroidPhone.mro())

class Company:
    def_init__(self,name):
          self.name=name
    def company_name(self):
          print(f"company name is {self.name}")
class Employee:
    def init(self,name,empname,empid):
          self.empname=empname
          self.empid=empid
 class Manager(Company,Employee):
           def init(self,empname,designation="manager"):
                  self.empname= super().init(empname)
                  self.designation=designation
            def workingin(self):
                  print(f"{empname} is working as {designation}")
gc = Manager()
gc.workingin()
Manager.mro()

class University:
    def __init__(self,grade,courses):
        self.grade = grade
        self.courses = courses
        print(f'{self.grade},{self.courses}')
        
class School(University):
    #def __init__(self,grade,courses,name):
    def __init__(self,name):
        #super().__init__(grade,courses)
        self.name = name
        print(f'{self.grade},{self.courses} and {self.name}')

un=University('B','Python')
#sc = School("A","All","St.Lawrencce")  
sc = School("St.Lawrencce") 
print(School.mro())
#like throw & catch-for this we require super in inheritance. else we can implement inheritance even without super() when not passing parameters

#Instance Method , Instance variable
#Class Method ,  Class Variable
#Static Method , Static variable(class variable itself is a static variable which is declated inside class but outside any methods)
    (dont depend on class/instance variables)

class Person:
        counter=0   #class variable(also called as static variable)
        def __init__(self,a='ravi',b='male'):
                self.name=a		# THESE are called attributes or instance or data variables.
                self.gender=b
                Person.counter=Person.counter+1
            
        def showinfo(self):  #instance method
            #this function w/t @classmethod can be called only with object not class name
                print('name:',self.name)
                print('gender:',self.gender)     
            
        @classmethod    #any method with decorator @classmethod becomes a class method
        def show_the_count(cls):   #even if cls is written as clp it works its just a variable of calssmethod
            #this function with @classmethod can be called either with object/class name
                print('number of objects created so far:',cls.counter)
                print('my name is milestone')
            
        @staticmethod
        def add(a,b):
            return a+b


Person.show_the_count()  #calling class method just with class name w/t creating objects
res=Person.add(2,3)      #calling static method just with class name w/t creating objects
print(res)
Person.showinfo()  #but cannot call instance method w/t creating objects

#

class Temperature:

    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32

print(Temperature.celsius_to_fahrenheit(25))

t=Temperature()
t.celsius_to_fahrenheit(25)

class Temperature:

    #@staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32

print(Temperature.celsius_to_fahrenheit(25))

t=Temperature()
t.celsius_to_fahrenheit(25)

# #jana chandra 
class Employee:
    company = "Bank of America"    #class Variable
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
    def display_employee(self):
        print(f"Employee ID: {self.emp_id}, Name: {self.name}")
    @classmethod
    def display_company(cls):
        print(f"Company: {cls.company}")
    @staticmethod
    def calculate_bonus(salary):
        return salary * 0.10
emp1 = Employee(101, "Jyothi")
emp2 = Employee(102, "Durga")
emp1.display_employee()      #instance method
emp2.display_employee()
Employee.display_company()     #class method
bonus = Employee.calculate_bonus(100000)  #static method
print(f"Bonus: {bonus}")

1.instance , class & static methods can be accessed using objects
2.class & static methods can be accessed even with just class name. but instance method cannot be accessed with class name
3.static method cannot access class variables & instance variables.  class method can access class variables.
4.static method dont require 1st parameter as cls/self

#Overriding
#function name of child class is same as parent class function name. but the functionalities are different
class employee :
	def __init__(self,nm,sal):
		self.name=nm
		self.salary=sal
	def getname(self):
		return self.name
	def getsalary(self):
		return self.salary

	
class salesOfficer(employee):   #here employee is parent class being inherited by child class salesOfficer
	def __init__(self,nm,sal,inc):
		super().__init__(nm,sal)
		self.incnt=inc
	def getsalary(self):			#here overriding happens as getsalary() is redefined
		return self.salary + self.incnt

class HR(employee):
    pass

e1=employee("Rajesh",9000)
print("total salary for {} is Rs {}".format(e1.getname(),e1.getsalary()))

s1=salesOfficer("kiran",10000,1000)
print("total salary for {} is Rs {}".format(s1.getname(),s1.getsalary()))

#Encapsulation-AccessSpecifiers
class car:
    def __init__(self,a=10):    
        self.speed=a      #public variable
        self._speed=a     #private variable
        self.__speed=a    #strongly private
    def get_speed(self):
        print("public in parent class",self.speed)  
        print("Private in parent class",self._speed)
        print("Strongly private in parent class",self.__speed)
    def set_speed(self,a):
        self.speed=a 
        self._speed=a
        self.__speed=a

c=car()
c.speed

c._speed

c.__speed

oba=car()
oba.get_speed()


oba.set_speed(50)
oba.get_speed()


oba.speed=70
oba.get_speed()


oba._speed=80
oba.get_speed()


oba.__speed=90
oba.get_speed()



own class cannot access strongly private but can access private & public outside the class
inherited classes cannot access private & strongly private outside the class
public variables can be accessed outside the class

#task : implement public , private & strongly private variables using inheritance


class Bank_Account:
    Bank_name="BOA"
    acctno=""
    __balance=float()
    def init(self,addr,branch):
        self.addr=addr
        self.branch=branch
        
class Customer(Bank_Account):
    def init(self,name,acct_no):
        self.name=name
        self._acct_no=acct_no
    def get_acct_bal(self):
        print(f'{self.name} has account {self._acct_no} and balance is {self.__balance}')
    def set_bal(self,bal):
        self.__balance=bal
 
print(F"Welcome to {Bank_Account.Bank_name}")       
cust=Customer("Vaishali",'1234567890')
cust.set_bal(1000)
cust.get_acct_bal()
print(F"outside access {cust.__balance}") #Error

2+3 #+ performing addition for numbers

'2'+'3'  #+ performing concatenation for string

+ operator can also add objects 

the same + operator is behaving differently based on the operands

class Person:
    def __init__(self,a='ravi',b='male'): #we cant access a & b outside . they should be referred as name & gender
        self.name=a	#a is formal & name is actual argument
        self.gender=b
        print(' i am magic ')

    def __new__(self):
        print('i am new method')        

    def showinfo(self):
        print('name:',self.name)  #here self.name is like class variable where as a is local varaible of funciton init
        print('gender:',self.gender)

c1=Person()

#c2=Person('nida','female')

2+'hello'

str(2)+'hello'



class distance:
        def __init__(self,x,y):
                self.feet=x
                self.inches=y
        def __add__(self,other):                        #if not written like this + will simply concatenates strings.
                print(' am in addition with + operator overloading')
                final_feet=self.feet+other.feet         #self.feet refers to feet in 1st operand & other.feet refers to feet in 2nd operand.
                final_inches=self.inches+other.inches   #self.inches refers to inches in 1st operand & other.inches refers to inches in 2nd operand.
                if final_inches>=12:                    #condition dat if inches becomes more than/equal to 12,one feet will be added to total feet.
                        final_feet=final_feet+1         
                        final_inches=final_inches-12    #as this is how feet & inches are added.
                return distance(final_feet,final_inches)
        def __str__(self):                              #overrirding str method to print desired string
                print('am in string magic method')
                return "distace:"+str(self.feet)+"feet and "+str(self.inches)+"inches"

d1="5 feet and 9 inches"
d2="6 feet and 11 inches"
d3=d1+d2
print(d3)

#d3.showinfo()
#d3.__add__()
#d3.__str__()



d1=distance(9,10)
d2=distance(8,9)
d3=d1+d2  #operator overloading
print(d3)

from abc import ABC, abstractmethod

class Shape(ABC): # Inherits from ABC to be an abstract class
    @abstractmethod
    def area(self): # Abstract method with no implementation
        pass
    @abstractmethod
    def circumferance(self): # Abstract method with no implementation
        print('circum')  #
    @abstractmethod
    def perimeter(self): # Another abstract method
        pass
    def describe(self): # A concrete method
        print(f"This shape has an area of {self.area()} and a perimeter of {self.perimeter()} {self.circumferance()}.")

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def area(self): # Provides implementation for area
        return 3.14 * self.radius * self.radius
    def perimeter(self): # Provides implementation for perimeter
        return 2 * 3.14 * self.radius
    def circumferance(self):
        return 2+5

#shape = Shape() # This would raise a TypeError
#earlier parent classes were able to create objects but here parent classes which are abstract class are not able to create objects

c=Circle(5)
c.describe()

circle = Circle(5)
circle.describe() # Output: This shape has an area of 78.5 and a perimeter of 31.4.

singleton

from abc import ABC, abstractmethod
# Abstract Class
class Vehicle(ABC):
 # Abstract Method
 @abstractmethod
 def start(self):
 pass
class Car(Vehicle):
 def start(self):
 print("Car starts with a key")
class Bike(Vehicle):
 def start(self):
 print("Bike starts with a self-start button")
car = Car()
car.start()
bike = Bike()
bike.start()

from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount):
        pass
class CreditCardPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ₹{amount} using Credit Card")
class UpiPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ₹{amount} using UPI")
credit = CreditCardPayment()
upi = UpiPayment()
credit.make_payment(5000)
upi.make_payment(1500)



import mnk
def monkey_f(self): 
     print ("monkey_f() is being called") 
# replacing address of "func" with "monkey_f" 

mnk.A.func = monkey_f  #assigning new function
obj = mnk.A() 

# calling function "func" whose address got replaced with function "monkey_f()" 
obj.func()

#useful when you want to test at the runtime when u relize to check with other parametes

class Calculator:
    pass
def add(self, a, b):
    return a + b

Calculator.add = add  
c = Calculator()
print(c.add(10, 20)

class Student:
    def englishLearning(self):
        print("English Learning")
        
import mnk
def mathsLearning(self):
     print("MathsLearning")
mnk.Student.englishLearning=mathsLearning
o1=mnk.Student()
o1.englishLearning()

#bank.py file
class Bank:
    def interest(self):
        print("Interest Rate: 5%")

        
import bank
def new_interest(self):
    print("Interest Rate: 7%")
bank.Bank.interest = new_interest
obj = bank.Bank()
obj.interest()









