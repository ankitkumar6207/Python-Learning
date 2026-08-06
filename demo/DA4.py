python file 4
# Generated from: DA_TCS_D4_kzk8c.ipynb
# Converted at: 2026-07-11T04:31:21.370Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

Advanced list comprehension
Lambda functions
Map, filter, reduce functions in depth
Multithreading
Multi processing
Coroutines
Awaitables - Running an asyncio Program
Logging basics
Scheduling

#comprehensions always work in inside out approach (initializer & counter)
print('===========normal way of creating lists============')
alph=[]
for letter in 'word':
	alph.append(letter)
print (alph)

print('===========List Comprehension way of creating lists============')
lc=list(letter for letter in 'word')
print(lc )

task
list , sets , dictionary comprehension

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
print()
# Dictionary
char_count_dict = {
    word : {ch : word.count(ch) for ch in set(word)} for word in words
}
print("Dictionary:-- ", char_count_dict)

#==================here lambda does the def & return work in single word lambda.==================
def square1(num):
	result = num**2
	return result
print(square1(2))
print('------------------------------------------------------------------------')
def square2(num):			#3 line to 2 line
	return num**2
print(square2(2))
print('------------------------------------------------------------------------')
def square3(num):return num**2 		#2 line to 1 line
print(square3(2))



print('------------------------------------------------------------------------')
square4=lambda num:num**2  #1 line function definition. def & return is replaced by lamda
print(square4(6))
print('------------------------------------------------------------------------')
print(lambda num:num**2  #1 line function definition. p3 no brackets. here function name is used as a variable
#=====================using LAMDA EXPRESSION======================

n=int(input("enter a number"))
even_odd=lambda x: "even" if x%2==0 else "odd"
print(even_odd(n))

n=int(input("enter a the Balance"))
check_balance = lambda balance: "Minimum Balance Maintained" if balance >= 1000 else "Penalty Applicable"
print(check_balance(n))

#=====================map===================
def square_cube(n):
	square=n*n
	cube=square*n
	return square,cube
    
print(square_cube(3))

print(square_cube(4))

print(square_cube(5))

print(square_cube(2))

print(list(map(square_cube,[2,3,4,5])))


map_sc=map(square_cube,[2,3,4,5])
print(list(map_sc))

sum([2,4,5])

from functools import reduce #output of reduce is a single value
a=[47,11,42,13]
print(reduce(lambda x,y:x+y,a)) 

numbers = [14, 32, 51, 65, 22]
print(reduce(lambda a, b: a if a > b else b, numbers))

max(numbers)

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
list(filter(lambda num:num%2==0,numbers))           #gives o/p [0,2,4,6,8]

task is implement map reduce filter

#Map example
numbers = [1, 2, 3, 4]
result = list(map(lambda x: x**3, numbers))
print(result)
#reduce example
from functools import reduce
numbers = [40, 10, 80, 20]
result = reduce(lambda x, y: x if x < y else y, numbers)
print(result)
#filter example
numbers = [-2, 5, -7, 8, 10]
result = list(filter(lambda x: x < 0, numbers))
print(result)

from functools import reduce
employees = [
 {"name": "Jyothi", "salary": 50000},
 {"name": "Muskan", "salary": 75000},
 {"name": "Manikanta", "salary": 40000},
 {"name": "Harshita", "salary": 90000}
]
hike_salary = list(map(lambda x: x["salary"] * 1.1, employees))
high_salary = list(filter(lambda x: x > 60000, hike_salary))
total_salary = reduce(lambda x, y: x + y, high_salary)
print("After Hike:", hike_salary)
print("Salary > 60000:", high_salary)
print("Total:", total_salary)

==============================Multi tasking using 1.multithreading  2.multhi processing=====================

#normal is - waiting for one to complete . one after the other only
import time
from time import sleep, time
def print_cube(num):
    #time.sleep(4)
    sleep(4)
    print("Cube: {} \n" .format(num * num * num))
def print_square(num):
    #time.sleep(4)
    #sleep(4)
    print("Square: {}  \n" .format(num * num))
start_time = time()
print_square(100)
print_cube(100)
print("Done!")
end_time=time()
print("time :", end_time-start_time)

#With Threading : but here no waiting for other to finish . instead all starts concurrently by getting handled by different threads
import time
import threading
from time import sleep, time
def print_cube(num):
    #time.sleep(4)
    sleep(4)
    print("Cube: {} \n" .format(num * num * num))
def print_square(num):
    #time.sleep(4)
    sleep(4)
    print("Square: {}  \n" .format(num * num))
if __name__ =="__main__":
    t1 = threading.Thread(target=print_square, args=(100,))
    t2 = threading.Thread(target=print_cube, args=(100,))
    s = time()
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("Done!")
    e=time()
    print("time :", e-s)

import time
import threading
from time import sleep, time
import multiprocessing 
#from multiprocessing import Process
#import sys
def print_cube(num): 
    print("Cube: {}".format(num * num * num)) 
    #sys.stdout.flush()
def print_square(num): 
    print("Square: {}".format(num * num)) 
    #sys.stdout.flush()
if __name__ == "__main__": 
    # creating processes 
    p1 = multiprocessing.Process(target=print_square, args=(10, )) 
    p2 = multiprocessing.Process(target=print_cube, args=(10, )) 
    # starting process 1 
    s = time()
    p1.start()     # starting process 2 
    p2.start()     # wait until process 1 is finished 
    p1.join()     # wait until process 2 is finished 
    p2.join()     # both processes finished 
    print("Done!")
    e=time()
    print("time :", e-s)

import os
os.getcwd()

!python mp.py

from time import sleep, time
from multiprocessing import Process
from threading import Thread

def print_cube(num):
    sleep(4)
    print(num**3)
def print_square(num):
    sleep(4)
    print(num**2)
def print_root(num):
    sleep(4)
    print(num**0.5)
def print_num(num):
    sleep(4)
    print(num)
def print_half(num):
    sleep(4)
    print(num/2)

if __name__ == "__main__":
    print("-"*40)
    print("Normal")
    s = time()
    print_cube(40)
    print_square(40)
    print_num(40)
    print_half(40)
    print_root(40)
    e=time()
    print("time :", e-s)
    
    print("-"*40)
    print("Threading")
    t1 = Thread(target=print_cube, args=(40,))
    t2 = Thread(target=print_square, args=(40,))
    t3 = Thread(target=print_num, args=(40,))
    t4 = Thread(target=print_root, args=(40,))
    t5 = Thread(target=print_half, args=(40,))
    thread_list = [t1,t2,t3,t4,t5]
    s = time()
    for thrd in thread_list:
        thrd.start()
    for thrd in thread_list:
        thrd.join()
    e = time()
    print("time :", e-s)

    print("-"*40)
    print("Multiprocessing")
    p1 = Process(target=print_cube, args=(40,))
    p2 = Process(target=print_square, args=(40,))
    p3 = Process(target=print_num, args=(40,))
    p4 = Process(target=print_root, args=(40,))
    p5 = Process(target=print_half, args=(40,))
    prc_ls = [p1,p2,p3,p4,p5]
    s = time()
    for prcs in prc_ls:
        prcs.start()
    for prcs in prc_ls:
        prcs.join()
    e = time()
    print("time :", e-s)

!python mp1.py

one process handling multiple threads
GIL

!python mnp2.py

from time import sleep, time
from threading import Thread
from multiprocessing import Process
def employee(name):
    sleep(2)
    print(f"Employee: {name}")
if name == "__main__":
    names = ["Selva", "Vishnu", "John", "Kumar", "Sam"]
    print("Normal")
    start = time()
    for name in names:
        employee(name)
    print("Time:", time() - start)
    print("\nThreading")
    threads = []
    start = time()
    for name in names:
        t = Thread(target=employee, args=(name,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("Time:", time() - start)
    print("\nMultiprocessing")
    processes = []
    start = time()
    for name in names:
        p = Process(target=employee, args=(name,))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    print("Time:", time() - start)

===== MULTITHREADING =====
Preparing Burger - Step 1
Preparing Pizza - Step 1
Preparing Pizza - Step 2
Preparing Burger - Step 2
Preparing Pizza - Step 3
Preparing Burger - Step 3
Food Preparation Completed
===== MULTIPROCESSING =====
Delivering Burger - Location 1
Delivering Pizza - Location 1
Delivering Burger - Location 2
Delivering Pizza - Location 2
Delivering Burger - Location 3
Delivering Pizza - Location 3
Food Delivery Completed

import time

def get_customer():
    print("Fetching customer details...")
    time.sleep(2)
    print("Customer details fetched")

def check_inventory():
    print("Checking inventory...")
    time.sleep(2)
    print("Inventory checked")

start = time.time()
get_customer()
check_inventory()
print("Normal function Time:", time.time() - start)
import threading
import time

def get_customer():
    print("Fetching customer details...")
    time.sleep(2)
    print("Customer details fetched")

def check_inventory():
    print("Checking inventory...")
    time.sleep(2)
    print("Inventory checked")

start = time.time()
t1 = threading.Thread(target=get_customer)
t2 = threading.Thread(target=check_inventory)
t1.start()
t2.start()
t1.join()
t2.join()
print("Multithreading Time:", time.time() - start)
from multiprocessing import Process
import time

def calculate_discount(order_id):
    print(f"Calculating discount for Order {order_id}")
    total = 0
    for i in range(2000):
        total += i * i
    print(f"Completed Order {order_id}")

start = time.time()
p1 = Process(target=calculate_discount, args=(101,))
p2 = Process(target=calculate_discount, args=(102,))
p1.start()
p2.start()
p1.join()
p2.join()
print("Multiprocessing Time:", time.time() - start)

import threading,multiprocessing,time
def download(file):
    print(f"Downloading {file}...")
    time.sleep(2)
    print(f"{file} Downloaded")
files = ["File1.pdf", "File2.pdf", "File3.pdf"]
s=time.time()
for i in files:
    download(i)
e=time.time()
print(e-s)
threads = []
s=time.time()
for file in files:
    t = threading.Thread(target=download, args=(file,))
    threads.append(t)
for t in threads:
    t.start()
for t in threads:
    t.join()
e=time.time()
print(e-s)
process=[]
s=time.time()
for file in files:
    p = multiprocessing.Process(target=download, args=(file,))
    process.append(p)
for p in process:
    p.start()
for p in process:
    p.join()
e=time.time()
print(e-s)

#remember / resume. in gmail only first time for registration it will ask details of date of birth etc
#but once you are a member, you dont have to repeat all those steps from the beginning. directly give user name & password & start using gmail
#members & non members
#1st time users have to come from registration
#members can dirctly get on to the home 
def searcher():
    import time
    details = "Hello! I am Anindo. I am a python programmer. I love coding."
    # Some task that will take some times
    print('welcome to coroutines')
    time.sleep(10)
    #until above it should run once that is to take time to load text of 1000s lines but next time i cal this fn,
    #above lines wilnot run
    while True:
        text = (yield)#this tels am using searcher() as co routine.so next time u call this func,it runs only from here
        if text in details:
            print(f'Yes, "{text}" is in the Details.')
        else:
            print(f'Sorry, "{text}" is not in the Details.')
search = searcher() #making instance of co routine
print('Database is Loading... ')
next(search)
search.send('python')  #sent values are accessed by yield
user_input = input('Enter your keywords:')
search.send(user_input)
user_input = input('Enter your keywords:')
search.send(user_input)
search.close() #close a coroutine by calling the .close() method.once u r done,release resources so close it

Akash
bharat
ankit
gurumurthy
selva

def searcher():
    import time
    details = "Welcome to message"
    time.sleep(10)
    while True:
        text = (yield)
        text,to=text.split(',')
        print(f'Message {text} to {to} sent')
search = searcher() #making instance of co routine
next(search)
search.send("python,vaishali")  
user_input = input('Enter your keywords:')
search.send(f'{user_input},sarath')
user_input = input('Enter your keywords:')
search.send(f'{user_input},nandhini')
search.close() #close a coroutine by calling the .close() method.once u r done,release resources so close it

def ipl_schedule():
    print("IPL 2026 ")
    while True:
        team1, team2, venue = yield
        print(f"Match: {team1} vs {team2}")
        print(f"Venue: {venue}")
        print("-" * 30)
schedule = ipl_schedule()
next(schedule)
schedule.send(("MI", "CSK", "Wankhede Stadium"))
schedule.send(("RCB", "SRH", "Chinnaswamy Stadium"))
schedule.send(("KKR", "DC", "Eden Gardens"))
schedule.send(("GT", "RR", "Narendra Modi Stadium"))

def student_search():
    import time
    students = ["Selva", "Vishnu", "Kumar", "Sam"]
    print("Loading student database...")
    time.sleep(5)
    while True:
        name = (yield)
        if name in students:
            print(f"{name} is present.")
        else:
            print(f"{name} is not present.")
search = student_search()
next(search)
search.send("Selva")
search.send("Vishnu")
search.close()

def searcher():
    print('welcome to Hotel ')
    print("Hello! I am hotel receptionist. what do you need?")
    foods=["idly","dosa","vada"]
    while True:
        print("please give your item list")
        text = yield
        if str(text) in foods:
            print(f'Yes, "{text}" noted it down.')
        else:
            print(f'Sorry, "{text}" given item is not availble.')
search = searcher() 
next(search)#sent values are accessed by yield
user_input = input('please give your items:')
search.send(user_input)
user_input = input('please give your items:')
search.send(user_input)
search.close()

import time
def get_from_url(url):
    print("fetching data")
    time.sleep(10)
    print("fetched data")
    return "this is the string"
def searcher():
    details = get_from_url("mock URL")
    while True:
        text = (yield)
        if text in details:
            print(f'Yes, "{text}" is in the Details.')
        else:
            print(f'Sorry, "{text}" is not in the Details.')
search = searcher() 
next(search)
print('*'*50)
search.send('python')
time.sleep(1)
print('*'*50)
search.send('string')
print('*'*50)
search.send('this')
print('*'*50)
search.close()

# Ankit 
def employee_search():    
    import time    
    employees = ["Akash", "Manish", "Subham", "Rahul"]
    print("Loading Employee Database...")
    # Simulating database loading
    time.sleep(5)
    print("Database Loaded Successfully!")
    while True:
        name = (yield)
        if name in employees:
            print(f"{name} is an Employee")
        else:
            print(f"{name} not found")
search = employee_search()
print("Please wait..")
next(search)
while True:
    user_input = input("Enter Employee Name (or 'exit'): ")
    if user_input.lower() == "exit":
        search.close()
        print("Coroutine Closed")
        break
    search.send(user_input)

#By Aakash
def student_search():
    import time
    students = ["Aakash", "Rohit", "Ankit", "Priya", "Neha"]
    print("Loading student database...")
    time.sleep(3)
    print("Database Loaded Successfully!")
    while True:
        name = (yield)
        if name in students:
            print(f"{name} found in database.")
        else:
            print(f"{name} not found.")

search = student_search()
next(search)
search.send("Aakash")
search.send("Rahul")
search.send("Priya")
search.close()

def printer(name):
    while True:
        message = yield
        print(f"{name}: {message}")
c1 = printer("Coroutine 1")
c2 = printer("Coroutine 2")
next(c1)
next(c2)
c1.send("Hello")
c2.send("Python")
c1.send("World")

circular import : to avoid this dont give ur module as system module name

#asyncio
!python asyn.py

#!python mp.py
#error running in jupyter notebook
print('===========without using asyncio========')
import time
def func1():
    print("Function 1 started..")
    time.sleep(2)
    print("Function 1 Ended")
def func2():
    print("Function 2 started..")
    time.sleep(2)
    print("Function 2 Ended") 
def func3():
    print("Function 3 started..")
    time.sleep(2)
    print("Function 3 Ended")
def func4():
    print("Function 4 started..")
    time.sleep(2)
    print("Function 4 Ended") 
def main():
    func1(),
    func2(),
    func3(),
    func4(),
    print("Main Ended..")
main()
print('==============using asyncio===========================')
import asyncio
async def func1():
    print("Function 1 started..")
    #await asyncio.sleep(1)
    await asyncio.sleep(1)
    print("Function 1 Ended")
async def func2():
    print("Function 2 started..")
    await asyncio.sleep(1)
    print("Function 2 Ended") 
async def func3():
    print("Function 3 started..")
    await asyncio.sleep(1)
    print("Function 3 Ended")
async def func4():
    print("Function 4 started..")
    await asyncio.sleep(1)
    print("Function 4 Ended") 
async def main():
    L = await asyncio.gather(
        func1(),
        func2(),
        func3(),
        func4(),
    )
    print("Main Ended..")
asyncio.run(main())


#asyncio
!python asyn.py

#just like how manager in restaurant dont waste time waiting for 1 customer to order & finish the meal
#customer 1 orders meal-meal is getting prepared. meanwhile manager dont waste time waiting for meal to get prepared
#while cusotmer 1 is waiting after giving the order, manager will go to customer 2 to take order. on the whole
#neithier manager, nor other customers are waiting. no time waste & no resources waste. resource are all time busy
#here resources are always busy w/t wasting time

#5 customers wanting to have lunch in a restaurant
#Multithreading-manager takes orders same time but 1 after the other but all 5 customers should be available in the restaurant at the same 
    goes sequentially at same time
    1 processor-multiple threads

#Multiprocessing-5 customers-5 managers-taking order & serving at the same time
    
#Asyncio-1 manager is serving customer1-by the time meal is getting prepared, manager will check if customer 2 has come during waiting period of customer 1
    if yes, it will go & serve customer 2 . else it will wait. 
    only when customer1 is in waiting period, it will go to customer.
    but 

Server side real time implementation-
    serves engineer1 & when engineer1 is busy doing other work, server will give service to other engineer2. w/t wasting power cunsumption
    the system is on weather engineer 1or engineer 2 uses it or not. anyways the electricity is  running. 
light is on in a room weather you use it or leave , electricity is still in use.  (it is not sensor based or automatic on off)
in TCS , Depends upon if it is using same database or individual database for its 5 different projects

#while downloading multiple files/uploading multiple files on google drive 

#asyncio
!python asyn.py

#Aakash
import asyncio
async def order_pizza():
    print("Ordering Pizza...")
    await asyncio.sleep(10)
    print("Pizza Received")
async def watch_tv():
    print("Watching TV")
async def main():
    await asyncio.gather(order_pizza(),watch_tv())
asyncio.run(main())

import asyncio
import time
print("=========== Using AsyncIO ===========")
async def download_server1():
    print("Downloading from Server 1...")
    await asyncio.sleep(3)
    print("Server 1 Download Complete")
async def download_server2():
    print("Downloading from Server 2...")
    await asyncio.sleep(3)
    print("Server 2 Download Complete")
async def download_server3():
    print("Downloading from Server 3...")
    await asyncio.sleep(3)
    print("Server 3 Download Complete")
async def main():
    start = time.time()
    await asyncio.gather(
        download_server1(),
        download_server2(),
        download_server3()
    )
    end = time.time()
    print(f"Total Time: {end-start:.2f} seconds")

 asyncio.run(main())

import asyncio,time
async def download_file(file_name):
    print(f"Downloading {file_name}...")
    await asyncio.sleep(2)
    print(f"{file_name} downloaded successfully.")
async def main():
    print("Download started...\n")
    await asyncio.gather(
        download_file("Python.pdf"),
        download_file("Django.pdf"),
        download_file("Pandas.pdf"),
        download_file("NumPy.pdf")
    )
    print("\nAll downloads completed.")
    print("="*40)
#asyncio.run(main())
await main()
def download_file(file_name):
    print(f"Downloading {file_name}...")
    time.sleep(2)
    print(f"{file_name} downloaded successfully.")
    
def main():
    download_file("Python.pdf"),
    download_file("Django.pdf"),
    download_file("Pandas.pdf"),
    download_file("NumPy.pdf")
        
main()

!python asyn.py

============================Logging===============================

import logging   
logging.basicConfig(filename='TCSjuly_capture.log', level=logging.DEBUG,format='%(asctime)s %(levelname)s: %(message)s')

#2026-07-10 10:40:33,              601 INFO:                       Division successful. x=10, y=2, result=5.0
#2026-07-10 10:40:33,602 ERROR: Tried to divide by zero. x=10, y=0

def divide(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        logging.error("Tried to divide by zero. x=%s, y=%s", x, y)
    else:
        logging.info("Division successful. x=%s, y=%s, result=%s", x, y, result)
        return result
# Test the divide function
print(divide(10, 2))  # Output: 5.0
print(divide(10, 0))  # Output: None

#write a code that has all logging levels & it has to be recorded in log file
import logging
# Set the Logging configuration
logging.basicConfig(filename="example1.log", level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
def divide(x, y):
    logging.debug(f"Received inputs x={x}, y={y}")    
    try:
        result = x / y
    except ZeroDivisionError:
        logging.error(f"Tried to divide by zero: x={x}, y={y}")
        return None
    else:
        logging.info(f"Division successful: x={x}, y={y}, result={result}")
        return result
    finally:
        logging.debug("Executed divide function.")
# Logging all levels
logging.debug("This is a DEBUG message - for detailed diagnostic output.")
logging.info("This is an INFO message - general info about program.")
logging.warning("This is a WARNING message - something unexpected, but continuing.")
logging.error("This is an ERROR message - a more serious problem.")
logging.critical("This is a CRITICAL message - very serious error, possibly crashing.")
print(divide(10, 2))   
print(divide(10, 0))

import os
os.getcwd()

import logging
from logging.handlers import TimedRotatingFileHandler
import time
# Create a handler that rotates the log every 10 seconds
handler = TimedRotatingFileHandler(
    "selva.log",
    when="S",        
    interval=10,     
)
logger = logging.getLogger("SelvaLogger")
logger.setLevel(logging.INFO)
logger.addHandler(handler)
for i in range(1, 6):
    logger.info(f"Selva Vishnu attended Python training - Session {i}")
ogger    time.sleep(4)

#Subhradeep
import logging
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
print("Implementing Rotating Handler")
ro_handler = RotatingFileHandler("python_course.log", 
            maxBytes = 1024, 
            backupCount = 2
    )
    
logger = logging.getLogger("PYCourse")
logger.addHandler(ro_handler)
logger.setLevel(logging.INFO)
for i in range(100):
    logger.info(f"Studying chapter {i} completed")
    
print("-"*50)
print("Implementing Timed Rotating Handler")
t_ro_handler = TimedRotatingFileHandler("bank.log", 
            when = "S",
            interval = 10,
            backupCount = 2
    )
    
logger_bank = logging.getLogger("Transaction")
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
t_ro_handler.setFormatter(formatter)
logger_bank.addHandler(t_ro_handler)
logger_bank.setLevel(logging.INFO)
for i in range(100):
    logger_bank.info(f"Transaction {i} completed")
    
print("-"*50)

import logging
import time
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler


attendance_logger = logging.getLogger("AttendanceLogger")
attendance_logger.setLevel(logging.INFO)

attendance_handler = RotatingFileHandler(
    "attendance.log",   
    maxBytes=200,       
    backupCount=2   
)

attendance_logger.addHandler(attendance_handler)
activity_logger = logging.getLogger("ActivityLogger")
activity_logger.setLevel(logging.INFO)

activity_handler = TimedRotatingFileHandler(
    "activity.log",     
    when="s",           
    interval=5,        
    backupCount=2    
)

activity_logger.addHandler(activity_handler)
students = ["Aakash", "Rohit", "Priya", "Ankit", "Neha"]

for i in range(15):
    student = students[i % len(students)]
    attendance_logger.info(f"{student} marked PRESENT")
    activity_logger.info(f"{student} logged into the student portal")
    print(f"{student} processed")
    time.sleep(1)
print("Logging Completed!")

import logging
from logging.handlers import RotatingFileHandler
import time
handler = RotatingFileHandler("maxbytes.log", maxBytes=2000, backupCount=3)
logger = logging.getLogger("MaxbutesLogger")
logger.setLevel(logging.INFO)
logger.addHandler(handler)
def place_order(cust_name, item):
    try:
        logging.info(f"Order received from {cust_name}")
        menu = ["Pizza", "Burger", "Pasta"]
        if item not in menu:
            logging.error(f"{item} not in Menu")
            return
        logging.info(f"Preparing {item}")
        time.sleep(10)
        logging.info(f"Order for {cust_name} is ready")
    except Exception as e:
        logging.debug(f"Exception occured,debug message: {e}")
        logging.warning("Its a warning")
        logging.critical("Internet is down")

#!pip install schedule
#works like alarm in mobile
# Schedule Library imported - scheduling functions within the same python file. 
#you can also schedule code in other python file
import schedule
import time
# Functions setup
def add():
    print('add',2+3)
def company():
    print("i am working in netapp")
def course():
    print("Study and work hard")
# Task scheduling - Schedule above functions to run every 10 seconds
schedule.every(10).seconds.do(add)
schedule.every(15).seconds.do(company)
schedule.every(20).seconds.do(course)
# Loop so that the scheduling task keeps on running all time.
while True:
    # Checks whether a scheduled task is pending to run or not
    schedule.run_pending()
    time.sleep(1)

#schedule function from different module
#Schedule a funciton in the same
#implement exit based on some condition(keyboard button/some condition)

import schedule
import time
import schedule_netapp
# Schedule to run daily at 9:00 AM            schedule.every().day.at("9:00").do(run_etl)
# # Schedule the ETL to run every 2 minutes
schedule.every(2).minutes.do(schedule_netapp)
print("ETL Scheduler started. Waiting for scheduled time...")
while True:
    schedule.run_pending()
    time.sleep(60)

import sched
import time
import datetime
scheduler = sched.scheduler(time.time, time.sleep)
def print_event(name):
    print(f'EVENT: {time.time()} - {name}')
def schedule_events():
    now = time.time()
    print(f'START: {now}')
    # Schedule event after 2 seconds delay
    scheduler.enter(2, 1, print_event, ('first',))
    # Schedule event after 3 seconds delay
    scheduler.enter(3, 1, print_event, ('second',))
    scheduler.run()
schedule_events()

#task.py
from datetime import datetime
def send_report():
    print(f"[{datetime.now()}] Report Generated")
def cleanup():
    print(f"[{datetime.now()}] Cleanup Completed")

#scheduling code 
import schedule
import time
from tasks import send_report, cleanup
schedule.every(5).seconds.do(send_report)
schedule.every(10).seconds.do(cleanup)
run_count = 0
max_runs = 5
while True:
    schedule.run_pending()
    time.sleep(1)
    run_count += 1
    
    if run_count >= max_runs * 6:
        print("Scheduler stopped")
        break

#priyanka Kotkar
import schedule
import time
def take_orders():
    print("Taking orders for new customers.")
def prepare_food():
    print("Preparing food for pending orders")
    
def generate_report():
    print("Generating restaurants sales report")
schedule.every(10).seconds.do(take_orders)
schedule.every(15).seconds.do(prepare_food)
schedule.every(20).seconds.do(generate_report)
print("Restaurant scheduler started")
while True:
    schedule.run_pending()
    time.seep(1)

#akash
import schedule
import time
from datetime import datetime
def task():
    print("Task Running")

schedule.every(1).seconds.do(task)
end_time = datetime.now().timestamp() + 30
while True:
    schedule.run_pending()
    if datetime.now().timestamp() >= end_time:
        print("30 seconds completed")
        break
    time.sleep(1)

import schedule
import time
def study():
    print("Selva Vishnu is studying Python.")
def break_time():
    print("Selva Vishnu, take a short break.")
schedule.every(5).seconds.do(study)
schedule.every(10).seconds.do(break_time)
while True:
    schedule.run_pending()
    time.sleep(1)