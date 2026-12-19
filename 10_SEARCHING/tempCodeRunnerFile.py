target = 8
flag = False
num = [2,3,4,5]
for i in num:
    if i == target:
        print("found element ")
        flag = True 
        break  

if not flag:
    print("element is not present")