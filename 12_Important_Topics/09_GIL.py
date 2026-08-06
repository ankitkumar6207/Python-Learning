# It is a lock (mutex) in CPython (the standard Python interpreter).

# GIL is a mechanism in CPython that ensures only one thread executes Python bytecode at a time, even on a multi-core CPU. This makes memory management simpler but limits true parallel execution for CPU-bound tasks.
    
# The GIL is a feature of CPython, the most common Python implementation. It is not a language feature of Python itself. Some other Python implementations (such as Jython or IronPython) do not use the same GIL mechanism. This distinction is appreciated in interviews because it shows you understand the difference between the Python language and a specific interpreter implementation.





# why gil was introduced 
# python object are stored in shared memeory
# imagine two threads modiying the same shared memeory at the same time   
# it arrises RACE condition 
# to solve this python introduced GIL

# suppoose we have three threads then only one thread will get gil 
# and other two will wait then after execution of one two will get it 


# where gil is helpful 
# suppose you are fetching data from somewhere using thread1 and internet is off 
# then python let thread2 run or thread 3 run and here this is helpful 

# but where gil is no helpful 
# suppose finding prime among 1 to 1000000 then thread 1 is executing and thread 2 and thread 3 has to wait and here only one thread can execute the python code 

# So using more threads usually doesn't make CPU-bound code faster.


# CPU-Bound ❌ Threading is not ideal

# Examples:
#     Machine Learning
#     Image Processing
#     Video Processing
#     Prime Number Calculation
#     Encryption


# I/O-Bound ✅ Threading is good
# Examples:
#     API Calls
#     Reading Files
#     Database Queries
#     Downloading Files
#     Web Scraping

