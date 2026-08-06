# A lock is a synchronization mechanism used to ensure that only one thread can access a shared resource at a time.

# imagine multiple people writing on the same whiteboard simaltaneously, then it might mix the data ,
# so we stop one person to write 

# With a lock:

#     One person writes.
#     The other waits.
#     After finishing, the first releases the lock.

# Exactly the same happens with threads.
# lets suppose there is one counter which is getting increase by two threads but sometime you will get 1 but you are expecting 2 , this is called race condition 


# Two or more threads access and modify the same shared data simultaneously, causing unpredictable results , this is called race condition 

# so solution for this is lock 
import threading
counter = 0
lock = threading.Lock() #

def increment():
    global counter
    for i in range(100000):
        lock.acquire()
        counter += 1 # critical section
        lock.release()

# we can also use context manager here
        # with lock:
        #   counter += 1
t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(counter)
# what is critical section : the code that access shared resources  
# only one thread should execute this part 

# what happens if one thread does not release the lock , 
# This is similar to a deadlock (or an application hang if no thread can proceed).

# That's why , context comanger should used 
# with lock:
 

# Lock can only be acquired once 
import threading
lock = threading.Lock()
lock.acquire()
lock.acquire()

# Program hangs because the same thread tries to acquire the lock it already owns.


# >> R Lock 
# so it is solved by RLock (Reentrant lock)
# the same thread can acquire the lock multiple times 
# you must call realease() the same number of times as acquire()

# >> when to use RLock 
# When one function holding a lock calls another function that also needs the same lock.

import threading
lock = threading.RLock()
def outer():
    with lock:
        inner()

def inner():
    with lock:
        print("Inside inner")

outer()

# with normal lock it would have become deadlock condition 
# With RLock, it works because the same thread is allowed to re-acquire the lock.


# GIL prevents multiple threads from executing Python bytecode simultaneously.
# Locks protect shared mutable data and ensure a sequence of operations happens atomically.


# Lock	                                     RLock
# Can be acquired only once by a thread	  Same thread can acquire multiple times
# Simpler and slightly faster	            Maintains an ownership count
# Can deadlock if re-acquired by the same thread	  Avoids self-deadlock




table = [[print(f"{i * j}") for j in range(2,11)] for i in range(2,11)]

