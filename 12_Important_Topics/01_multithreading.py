# imagine you have 5 task which will take 2 sec each if we execute it one by one then it will take 10 sec
# can we make it faster : yes 
# in python there are threee ways to do this

# 1. Multithreading
# 2. Multiprocessing
# 3. Coroutines (Asyncio)


# 1 Multithreading 
# Multiple threads run inside the same process.
# Threads share memory.

# ex : employees in office
# All employees share the same office.


# Best Use Case
#       ✅ Waiting Tasks (I/O Bound)
#         Download files
#         API Calls
#         Reading Files
#         Database Queries


# without threading 
import time

def download(name):
    print(f"Downloading {name}")
    time.sleep(2)
    print(f"{name} Downloaded")

start = time.time()

download("File1")
download("File2")
download("File3")

end = time.time()

print("Time:", end-start)
# Ouput : .... Time : 6 sec 



# using threading 
import threading
import time

def download(name):
    print(f"Downloading {name}")
    time.sleep(2)
    print(f"{name} Downloaded")

start=time.time()

t1=threading.Thread(target=download,args=("File1",))
t2=threading.Thread(target=download,args=("File2",))
t3=threading.Thread(target=download,args=("File3",))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

# here we join join() to stop the execution on main thread because if we dont do it then it might not wait and complete the main thread first then it will not wait for others thread to execute.
# it is making the main thread as synchronised 

end=time.time()
print("Time:",end-start)

# output : ... 2 sec 
# it become 2 sec instead of 6 sec 


# Threads share memory.
#     Process
#     Thread1
#     Thread2
#     Thread3
# One memory.

# But in python 
# GIL : Global Interpreter Lock

# Because of GIL
# Threads cannot truly execute Python bytecode in parallel within a single process for CPU-bound work.

# So threads are not good for CPU-heavy tasks.



# so for cpu heavy bound task multithreading is not good in python 
#     CPU Heavy Example
#     Prime Numbers
#     Image Processing
#     AI
#     Machine Learning




