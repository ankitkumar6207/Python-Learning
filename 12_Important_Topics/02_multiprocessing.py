# Multiprocessing
# Here Python creates :Multiple Processes Each process Has Own Memory Own Python Interpreter Own CPU Core

# where it is used 
# CPU Heavy Example
#     Prime Numbers
#     Image Processing
#     AI    
#     Machine Learning



from multiprocessing import Process
import time

def work(name):
    print(f"Working {name}")
    time.sleep(2)
    print(f"{name} Done")

start=time.time()

p1=Process(target=work,args=("A",))
p2=Process(target=work,args=("B",))
p3=Process(target=work,args=("C",))

p1.start()
p2.start()
p3.start()

p1.join()
p2.join()
p3.join()

end=time.time()

print("Time:",end-start)


# Why Multiprocessing? Suppose Finding Prime Numbers Each calculation Consumes CPU. HereEach Process gets

# CPU Core 1
# CPU Core 2
# CPU Core 3

# Real Parallelism 

# Thread vs Process
# Thread
# One House
# 3 People
# Share Kitchen


# Process
# 3 Houses
# Separate Kitchen
# Separate Electricity
# Separate Memory


import time
from multiprocessing import Process

def heavy_calculation(number):
    print(f"Starting calculation for {number}...")
    # A heavy loop that keeps the CPU busy
    sum = 0
    for i in range(number):
        sum += i * i
    print(f"Finished calculation for {number}.")


#without multiprocessing 
if __name__ == "__main__":
    numbers = [20000000, 20000000, 20000000, 20000000]
    start_time = time.time()

    # Runs one after the other
    for num in numbers:
        heavy_calculation(num)

    print(f"Sequential total time: {time.time() - start_time:.2f} seconds")
    # Output will be roughly 8.00 seconds


# with multiprocessing 
if __name__ == "__main__":
    numbers = [20000000, 20000000, 20000000, 20000000]
    start_time = time.time()
    processes = []

    # Create 4 separate processes, each assigned to a different CPU core
    for num in numbers:
        p = Process(target=heavy_calculation, args=(num,))
        processes.append(p)
        p.start() # Starts the process immediately

    # Wait for all 4 processes to finish before moving on
    for p in processes:
        p.join()

    print(f"Multiprocessing total time: {time.time() - start_time:.2f} seconds")
    # Output will be roughly 2.00 seconds (depending on your number of CPU cores)
