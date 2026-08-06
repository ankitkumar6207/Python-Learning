# 4. Invert a Dictionary

d={'A':1,'B':2,'C':3}

result = {v:k for k,v in d.items()}

print(result)

# method 2 
d={'A':1,'B':2,'C':3}

result={}

for key,value in d.items():
    result[value]=key

print(result)
