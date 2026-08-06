t = (("A",1),("B",2),("C",3))

{'A':1,'B':2,'C':3}


t = (("A",1),("B",2),("C",3))
d = {}
for key,value in t:
    d[key] = value
print(d)
print(dict(t))