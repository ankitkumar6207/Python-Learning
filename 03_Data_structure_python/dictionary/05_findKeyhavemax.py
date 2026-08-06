# 5. Find Key Having Maximum Value
d={'A':20,'B':55,'C':15}

print(max(d,key=d.get))


# method 2 
d={'A':20,'B':55,'C':15}

key=None
value=float("-inf")

for k,v in d.items():

    if v>value:
        value=v
        key=k

print(key)