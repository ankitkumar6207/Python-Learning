# 8. Create Odd-Even Dictionary
lst=list(range(1,9))

result={

lst[i]:lst[i+1]

for i in range(0,len(lst),2)

}

print(result)

# method 2 
lst=list(range(1,9))

result={

a:b

for a,b in zip(lst[::2],lst[1::2])

}

print(result)
