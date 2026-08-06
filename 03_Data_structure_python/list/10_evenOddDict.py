# Create a dictionary where odd numbers are keys and the next even numbers are values

#method 1 
lst = list(range(1,11))

result = {lst[i]:lst[i+1] for i in range(0,len(lst),2)}

print(result)



# method 2 
lst = list(range(1,11))

result = {a:b for a,b in zip(lst[::2],lst[1::2])}

print(result)