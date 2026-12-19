# 3. Merge Two Dictionaries

d1={'A':10,'B':20}

d2={'B':5,'C':15}

result = d1.copy()

for key,value in d2.items():

    result[key] = result.get(key,0)+value

print(result)

# method 2  
d1={'A':10,'B':20}

d2={'B':5,'C':15}
result = d1.copy()

for key,value in d2.items():
    if key in result:
        result[key] += value

    else:
        result[key] = value

print(result)