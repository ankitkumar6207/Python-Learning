import re
Pattern  = 'tcs'
re.search(Pattern,text)

a=re.search(Pattern,text)
print(a)
if a==None:
    print('string not found')

text="the agent's phone  number is 789-323-3234. Call soon! to the phone number. hope you have my phone number"
Pattern='number'
match=re.search(Pattern,text)  #storing in variable
print(match)
print(match.span())
print(match.start())
print(match.end())

match1=re.findall(Pattern,text) 
print(match1)

match1=re.findall(Pattern,text) 
len(match1)

for match2 in re.finditer(Pattern,text):
	print(match2)

import re
def data(id1):
    e_id = "[a-zA-Z0-9]+@[a-zA-Z0-9]+.[a-z]"            #"[a-zA-Z0-9]+@[a-zA-Z0-9]+\\.[a-z]"
    if re.match(e_id,id1):
        return True
    return False
s=input("enter email id:")
print(data(s))
#giving true for asma@gmai3l.com1. check

document=abc.txt
'asma@gmail.com' in document
#task for you is write a .txt file & enter some email ids & phone numbers along with some other data. 
# then use regular expression only to extract email ids & phone numbers(minimum 5 email ids & 5 phone numbers)


f=open('data.txt','w')
f.write('Bharath,bharath@gmail.com,8688468415\n')
f.write('Prerana,prerana@gmail.com,8643792457\n')
f.write('Vasavi,vasavi@gmail.com,9562783567\n')
f.write('teja,teja@gmail.com,8790265379\n')
f.write('naresh,naresh@gmail.com,8675289064')
f.close()
f=open('data.txt','r')
data=f.read()
f.close()
import re
emails=re.findall("[a-z0-9]+@+[a-z]+.[a-z]{2,}",data)
for i in emails:
    print(i)
numbers=re.findall(r"[7-9]\d{9}",data)
for i in numbers:
    print(i)