# 9. Count Occurrences Using Dictionary

lst=[1,2,2,3,3,3]

freq={}

for i in lst:
    freq[i]=freq.get(i,0)+1

print(freq)

# method 2 
freq={}

for i in lst:

    if i in freq:
        freq[i]+=1

    else:
        freq[i]=1

print(freq)