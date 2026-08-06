# Coroutine (Asyncio)

# when to use asyncio and when to use threading 
# suppose you have 1000 api calls to execute , so their coroutines is good option because it will only create 1 thread and execute it but in multithreading it needs to create 1000 thread, which is very heavy of memory. 

# neither asyncio nore multithreading is parallel it is concurrent 


# Feature	         Threading	          Asyncio
# Uses	         Multiple Threads	One Thread
# Switching	             OS	          await
# Memory	              Higher      	Lower
# Best For	          I/O	          Massive I/O
# CPU Parallelism	      No                 No

# (because of GIL for Python bytecode)


# ImagineYou order food.While waiting,YouRead Book.Instead of Standing near kitchen.That's Async.

# best use cases 
#     API Calls
#     Web Scraping
#     Downloading
#     Database
#     Network Programming


# What is async?
# Means
# This function can pause.


# What is await?
# Means Wait here.
# Meanwhile
# Let another coroutine execute.

# Instead of sitting idle,
# Python switches work.


# without async 
import time
def task():
    time.sleep(2)
    print("Done")


start=time.time()
task()
task()
task()
print(time.time()-start)

# output : 6 sec 

import asyncio
import time

async def task(name):
    print(f"Start {name}")
    await asyncio.sleep(2)
    print(f"End {name}")

async def main():
    await asyncio.gather(
        task("A"),
        task("B"),
        task("C")

    )
start=time.time()
asyncio.run(main())
print(time.time()-start)


async def task():
# Creates a coroutine.

# await something()
# Pauses the current coroutine and lets others run.

# asyncio.run(main())
# Starts the event loop and executes the main coroutine.

# asyncio.gather(task1(), task2(), task3())
# Runs multiple coroutines concurrently and waits for all of them to complete.


# 1. What is a Coroutine?
# A coroutine is a special function that can:
#     Pause its execution
#     Resume later
#     Cooperate with other coroutines

# You create a coroutine using async def.
async def greet():
    print("Hello")

greet() #: when i call it 
# it does not execute immediately.
# It returns a coroutine object.


# 2. What is asyncio?
# asyncio is a Python library that runs and manages coroutines.
# Without asyncio, the coroutine won't execute.


import asyncio
async def greet():
    print("Hello")
asyncio.run(greet())

# in a restro 
# The manager is asyncio.
# The waiters are coroutines.



# output
# Start A
# Start B
# Start C
# End A
# End B
# End C
# Time : 2 sec


# threading 
# OS controls switching.

# Coroutine
# Programmer controls switching using
# await



# Memory comparison 
# Multiprocessing
# Highest Memory

# Multithreading
# Medium

# Coroutine
# Lowest Memory

# CPU Heavy
# ↓
# Multiprocessing

# File Download
# ↓
# Multithreading

# 1000 APIs
# ↓
# Coroutine




async def task(name):
    print(f"start {name}")
    await asyncio.sleep(2)
    print()

async def main():
    await asyncio.gatther(
        task("task "),
        task()
    )

start = time.time()
asyncio.run(main())