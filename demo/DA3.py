python file 3 

# Generated from: DA_TCS_DA3_m5dxx.ipynb
# Converted at: 2026-07-11T04:31:11.618Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

Exception Handling
    1.Generic
    2.Specific
    3.raise
    4.global exceptions

Numpy
    1.Noraml to numpy array
    2.adding numpy arrays, side effects, calculation on entire numpy
    3.functions : array()  arrange() ones() zeroes() reshape()
    4.Files
    5.Matrix calculation
    6.Statistics : mean median mode

Pandas
    Series
    Dataframe
    CSV
    Data cleaning

print('hello

file not found error
ModuleNotFoundError

fp=open('xyz.txt')

import rst

a

'a'+2

print('now you are performing addition')
a=int(input('enter a'))
b=int(input('enter b'))
c=a/b  #either user/customer should be informed in advance to not divide by 0 or developer should smartly handle it
print(c)
print('now entring the important module')
speedL=50
print('here speed limit is 50')

#1.Specific
 #   1.one except with error name between one try & finally

try:
    print(z)   
    print('hello wipro')
except NameError:
    print("there was NameError!")
finally:
    print("finally this was printed")  #close files/database etc due to power shut down or any other reasons
    print('these are important ')

1.Specific
    1.one except with error name between one try & finally
    2.multiple excepts with respective error name between one try & finally
2.Generic
    1.except :
    2.except Exception as e :

#2.multiple excepts with respective error name between one try & finally
try:
    9/0
    print(z)   
    print('hello wipro')
except NameError:
    print("there was NameError!")
except ZeroDivisionError:
    print(' ther was ZeroDivisionError')
finally:
    print("finally this was printed")  #close files/database etc due to power shut down or any other reasons
    print('these are important ')

task-handle 10 specific errors with multiple excepts

cell = get_ipython().get_parent()['content']['code']
cell = cell.replace('\u00A0', ' ')
print(cell)

#Akash
def multiple_exceptions():
    try:
        a = 8/0
        with open("test.txt", "r") as f:
            print(f.read())
        print(f"II TCS employee and my emp_id is{emp_id}")
        print(f" My name is {name}")
        print(f" Employee Age is {age}")
        salary = int("hello")
        total = salary + age
        fruits = ["banana", "mango", "grapes"]
        print(fruits[5])
        person = {'name': 'ram', 'age': 20}
        print(person['email'])
        if age > 30
            print(age)
    except IDError:
        print("Emp id not found")
    except FileNotFoundError:
        print("File not found with this name")
    except Zero DivisionError:
        print("can not divide by zero")
    except NameError:
        print("Name not found")
    except AgeError:
        print("Invalid age!")
    except ValueError:
        print("Invalid value")
    except TypeError:
        print("Invalid operation")
    except IndexError:
        print("Index out of range")
    except KeyError:
        print("Invalid key")
    except SyntaxError:
	print("Invalid Syntax...")

#2.Generic      1.except :

Cell In[25], line 3
    def multiple_exceptions():
    ^
IndentationError: unexpected indent

https://www.bing.com/ck/a?!&&p=9a39a261dc5d71362bd51c5e8a709b930c28b69abf72d9f4c48028f15eba0cfdJmltdHM9MTc4MzQ2ODgwMA&ptn=3&ver=2&hsh=4&fclid=0bc8f1b1-0a0b-676f-213d-e6c10bb966d5&psq=python+beautifier&u=a1aHR0cHM6Ly9jb2RlYmVhdXRpZnkub3JnL3B5dGhvbi1mb3JtYXR0ZXItYmVhdXRpZmllcg
https://www.bing.com/ck/a?!&&p=22889002ae8d6a179c00b5192fdefad2172cdbf9d94cc3d3d3931df6dc755a1fJmltdHM9MTc4MzQ2ODgwMA&ptn=3&ver=2&hsh=4&fclid=0bc8f1b1-0a0b-676f-213d-e6c10bb966d5&psq=python+beautifier&u=a1aHR0cHM6Ly9mb3JtYXR0ZXIub3JnL3B5dGhvbi1mb3JtYXR0ZXI

 Cell In[26], line 3
    try:
    ^
SyntaxError: invalid non-printable character U+00A0

def multiple_exceptions():
    try:
        #a = 8 / 0
        with open("test.txt", "r") as f:
            print(f.read())
        print(f"II TCS employee and my emp_id is {emp_id}")
        print(f"My name is {name}")
        print(f"Employee Age is {age}")
        salary = int("hello")
        total = salary + age
        fruits = ["banana", "mango", "grapes"]
        print(fruits[5])
        person = {'name': 'ram', 'age': 20}
        print(person['email'])
        if age > 30:
            print(age)

    except FileNotFoundError:
        print("File not found with this name")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except NameError:
        print("Name not found")
    except ValueError:
        print("Invalid value")
    except TypeError:
        print("Invalid operation")
    except IndexError:
        print("Index out of range")
    except KeyError:
        print("Invalid key")
    except SyntaxError:
        print("Invalid Syntax...")


try:
    num = 0
    result = 10 / num
    my_list = [1, 2, 3]
    print(my_list[5])
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid input. Enter only numbers")
except IndexError:
    print("List index out of range")
except KeyError:
    print("Key not found")
except TypeError:
    print("Type mismatch")
except NameError:
    print("Variable not defined")
except AttributeError:
    print("Attribute not found")
except FileNotFoundError:
    print("File does not exist")
except ImportError:
    print("Module import failed")
except OverflowError:
    print("Number too large")
else:
    print("No exception occurred")
finally:
    print("Execution completed")

try:
    print(10 / 0)              # ZeroDivisionError
    print(int("abc"))          # ValueError
    print("10" + 5)            # TypeError
    print([1, 2, 3][5])        # IndexError
    print({"name": "Ankit"}["age"])  # KeyError
    open("sample.txt", "r")    # FileNotFoundError
    "Python".append("3")       # AttributeError
    print(user_name)           # NameError
    from math import xyz       # ImportError
    import fake_module         # ModuleNotFoundError
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)
except ValueError as e:
    print("ValueError:", e)
except TypeError as e:
    print("TypeError:", e)
except IndexError as e:
    print("IndexError:", e)
except KeyError as e:
    print("KeyError:", e)
except FileNotFoundError as e:
    print("FileNotFoundError:", e)
except AttributeError as e:
    print("AttributeError:", e)
except NameError as e:
    print("NameError:", e)
except ImportError as e:
    print("ImportError:", e)
except ModuleNotFoundError as e:
    print("ModuleNotFoundError:", e)
finally:
    print("Execution completed.")

multiple_exceptions()

ARUN V
#in above only one error at time is solved. so write multiple try except

import math
math.exp(100000)

import math
try:
    #10/0
    
    #age = int(input("Enter your age: "))
    
    #print(a)
    
    #a = 10
    #b = "20"
    #print(a+b)
    
    #print(math.exp(100000))
    #students = ["a", "b", "c"]
    #print(students[5])
    
    #name = "Python"
    #name.append("3")
    
    #employee = {"id": 101, "name": "Bharath"}
    #print(employee["salary"])
    
    #file = open("employee.txt", "r")
    #print(file.read())
    
    #import bharath
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("Please enter a valid integer.")
except NameError:
    print("Variable is not defined.")
except TypeError:
    print("Cannot add different data types.")
except OverflowError:
    print("Number is too large.")
except IndexError:
    print("Index is out of range.")
except AttributeError:
    print("Method not supported for this object.")
except KeyError:
    print("Key does not exist.")
except FileNotFoundError:
    print("File not found.")
except ModuleNotFoundError:
    print("Module not found.")
finally:
    print("final

try:
    result = 10 / 0
    lst = [10, 20, 30]
    print(lst[15])
    data = {"name": "John"}
    print(data["age"])
    num = int("abc")
    total = "10" + 5
    text = "hello"
    text.append("world")
    file = open("missing.txt", "r")
    print(undefined_variable)
    import fake_module
    raise RuntimeError("Custom runtime error")
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)
except IndexError as e:
    print("IndexError:", e)
except KeyError as e:
    print("KeyError:", e)
except ValueError as e:
    print("ValueError:", e)
except TypeError as e:
    print("TypeError:", e)
except AttributeError as e:
    print("AttributeError:", e)
except FileNotFoundError as e:
    print("FileNotFoundError:", e)
except NameError as e:
    print("NameError:", e)
except ModuleNotFoundError as e:
    print("ModuleNotFoundError:", e)
except RuntimeError as e:
    print("RuntimeError:", e)
except Exception as e:
    print("Unexpected Error:", e)
finally:
    print("Execution completed.")

try:
 a = int(input("Enter first number: "))
 b = int(input("Enter second number: "))
 print("Division:", a / b)
print(y)
 my_list = [10, 20, 30]
 print(my_list[5])
 my_dict = {"name": "Manikanta", "age": 22}
 print(my_dict["salary"])
 file = open("demo.txt", "r")
 print(file.read())
 
except ZeroDivisionError:
 print("Error: Cannot divide by zero")
 
except ValueError:
 print("Error: Please enter only numbers")
 
except IndexError:
 print("Error: List index is out of range")
 
except KeyError:
 print("Error: Key not found in dictionary")
 
except FileNotFoundError:
 print("Error: File not found")
 
except TypeError:
 print("Error: Invalid data type operation")
except NameError:
 print("Error: Variable is not defined")
except AttributeError:
 print("Error: Attribute or method not found")
except ImportError:
 print("Error: Module import failed")
except PermissionError:
 print("Error: No permission to access file")
 
else:
 print("Program executed successfully without errors")
finally:
 print("Program completed")

except Exception:
    print("An unexpected error occurred.")

try:
    a=20
    if a=20:
    return True    
    a=9/0
    print(z)
    g'
    z='a'+10
    val=int("abc")
    c=[10,20,30]
    print(c[5])
    k={"val":5}
    print(k['vals'])
    gen="zebra"
    gen.append(5)
    import Area
except IndentationError:
    print("Indentation Error")
except ZeroDivisionError:
    print("zero division error")
except NameError:
    print("name error")
except SyntaxError:
    print("syntax error")
except  TypeError:
    print("type error")
except  ValueError:
    print("value error") 
except KeyError:
    print("key error")
except IndexError:
    print("index error")
except AttributeError:
    print("attribute error")
except ModuleNotFoundError:
    print("Module Not found error")

print("Exception handling")
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("1. ZeroDivisionError:", e)
try:
    num = int("abc")
except ValueError as e:
    print("2. ValueError:", e)
try:
    lst = [1, 2, 3]
    print(lst[5])
except IndexError as e:
    print("3. IndexError:", e)
try:
    d = {"a": 1}
    print(d["b"])
except KeyError as e:
    print("4. KeyError:", e)
try:
    result = "2" + 2
except TypeError as e:
    print("5. TypeError:", e)
try:
    with open("non_existent_file.txt", "r") as f:
        f.read()
except FileNotFoundError as e:
    print("6. FileNotFoundError:", e)
try:
    x = 10
    x.append(5)
except AttributeError as e:
    print("7. AttributeError:", e)
try:
    import non_existing_module
except ImportError as e:
    print("8. ImportError:", e)
try:
    import math
    print(math.exp(1000))
except OverflowError as e:
    print("9. OverflowError:", e)
try:
    assert 2 + 2 == 5, "Math is broken!"
except AssertionError as e:
    print("10. AssertionError:", e)

#2.Generic

try:
    print(z)    #even though this is wrong, it got handled by except & code is running smoothly
    print('hello wipro')
except :             
    print("there was error!")
finally:
    print("finally this was printed")  #close files/database etc due to power shut down or any other reasons
a=4*15
print(a)
print('finally i learnt errors & exception handling')

#3.handling generic errors with type using Exception as e

try:
    #print(z)    #even though this is wrong, it got handled by except & code is running smoothly
    9/0
    print('hello wipro. ') #even if correct code is written it is not executed because as soon as it detected error above & jumped to except block
except Exception as e:            #through this we get wat  actual error is & type 
    print('Error=',e)
    print('ErrorType=',type(e))
finally:
    print("finally this was printed")  #close files/database etc due to power shut down or any other reasons
a=4*15
print(a)
print('finally i learnt errors & exception handling')



#user defined exception handler

class dobException(Exception):
    pass
year=int(input('enter the year of birth'))
age=2021-year
try:
    if age<=35 & age>20:
        print('the age is valid.you can apply for the exams')
    else:
        raise dobException  #instead of just giving print message here, i am converting in the form of exception
    #raise invalid  - gives error invalid not defined so give class name 
except dobException:
    print('the age is not within range.you cannot apply')

class Error(Exception):
    pass
class dobException(Error):
    pass
year=int(input('enter the year of birth'))
age=2021-year
try:
    if age<=35 & age>20:
        print('the age is valid.you can apply for the exams')
    else:
        raise dobException  #instead of just giving print message here, i am converting in the form of exception
    #raise invalid  - gives error invalid not defined so give class name 
except dobException:
    print('the age is not within range.you cannot apply')

global exception
In Python, a global exception handler is a mechanism to catch unhandled exceptions that occur anywhere in your program. 
Instead of the program crashing with a traceback, you can log the error, display a custom message, or perform cleanup.
There are several ways to implement this depending on your application.

Using sys.excepthook (Global Exception Handler)
Python provides a built-in hook for uncaught exceptions.
This works for exceptions that are not caught by any try-except block.

import sys

def global_exception_handler(exc_type, exc_value, exc_traceback):
    print("Global Exception Handler")
    print("Exception Type:", exc_type.__name__)
    print("Exception Message:", exc_value)

sys.excepthook = global_exception_handler

# Exception not handled anywhere
print(10 / 0)

!python globalE.py

!python globalE.py

sys.excepthook catches only one exceptions that are not caught by any try-except block. but if it was 2 uncaught errors print(10 / 0) print(y) then ?

sys.excepthook handles only the first unhandled exception because the program terminates immediately after an uncaught exception.

if there were other lines of code which has no error , evn these code are not executed. 
but in the case try except block, once the exception is caught & handled, rest of code is also executed.

import sys

print(f"Size of bool (True): {sys.getsizeof(True)} bytes")
print(f"Size of int (10): {sys.getsizeof(10)} bytes")
print(f"Size of float (10.01): {sys.getsizeof(10.01)} bytes")
print(f"Size of complex (1j): {sys.getsizeof(1j)} bytes")
print(f"Size of string ('a'): {sys.getsizeof('a')} bytes")

lt=[1,2,3,4,5]

lt+lt #concatenation

lt*3

#1.making normal array/list to numpy array 

import numpy as np
nm_arr=np.array([1,2,3,4,5])
print(nm_arr)
print(type(nm_arr))

nm_arr+nm_arr #mathematical operation

nm_arr*3

#input-take normal list as arran & convert to numpy array

nt=input('numpy arra')
b=eval(nt)
type(b)

b

b[2] #each item is 64 bits which is 8 bytes

print(b.nbytes)

c=np.array([1,2,3,4,5],dtype = np.int8)
print(c.nbytes)

#numpy for matrices
import numpy as np
a = np.arange(24)
print (a)

# now reshape it
b = a.reshape(2,4,3) #2 matrices of 4 rows & 3 columns->array[depth_index,row_index,column_index]
print (b)

create a 4*5 matrix without using arrange() 

#gowrishankar
import numpy as np
mat = np.array([x+1 for x in range(20)])
print(mat.reshape(4,5))

import numpy as np
data=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
matrix= np.array(data).reshape(4,5)
print(matrix)

numpy_array=np.array([1,2,3,7.8])
print(numpy_array)

numpy_array=np.array([1,2,'hi',3,7.8])
print(numpy_array)

numpy_array=np.array([1,True,2,'hi',3,7.8])
print(numpy_array)

numpy_array=np.array([1,2+10j,True,2,'hi',3,7.8])
print(numpy_array)

ht=[1,2,3,4]
wt=[5,6,7,8]
wt/ht**2



import numpy as np
np_ht=np.array(ht)
np_wt=np.array(wt)
bmi=np_wt/np_ht**2
bmi

#5.Boolean on normal arrays
bmi=[21.1,23.3,21.5,20.8,50]
print(bmi[1])
print(bmi>22)

#Boolean on numpy arrays
bmii=np.array(bmi)
print(bmii[1])
a=bmii>22
print(a)
print(bmii[a])
print(list(bmii[a]))
#to choose candidates for sports activities with BMI normal range. 

import numpy as np
x = np.ones([5,5,2],dtype=int)
print (x)

# array of five zeros. Default dtype is float-numpy zeros
import numpy as np
x = np.zeros((5,),dtype=int)
print (x)

FILES 
Syntax: numpy.save(file, arr, allow_pickle=True, fix_imports=True) 

Parameters:
file: File or filename to which the data is saved. If the file is a string or Path, a .npy extension will be appended to the file name 
     if it does not already have one. If the file is a file object, then the filename is unchanged.
arr : Array data to be saved. 
allow_pickle : Allow saving object arrays using Python pickles. Reasons for disallowing pickles include security (loading pickled data can 
      execute arbitrary code) and portability (pickled objects may not be loadable on different Python installations). Default: True 
fix_imports : Only useful in forcing objects in object arrays on Python 3 to be pickled in a Python 2 compatible way. 

Returns: Stores the input array in a disk file with ‘.npy’ extension.

#numpy to files
import numpy as np 
a = np.arange(5) 
np.save('array_file', a)

#Example 2: Importing text file into NumPy array by skipping first row
import numpy as np 
# skipping first row 
# converting file data to string 
data = np.loadtxt("NumpFiles.txt", skiprows=1, dtype='str') 
print(data)

print(type(data))

Pickle, json

Matrix
#[rows,columns]     [rowA:rowB, colA:colB]
create a matrix of 5*4
1.access only 1st row
2.access only any 3 column
3.access  2-4 rows
4.access  1 & 2 column
5.access element in 3rd row & 4th column

import numpy as np
a = np.arange(1, 21).reshape(5, 4)
print(a)
print('-------------')
print(a[0])
print('-------------')
print(a[:, 2])
print('-------------')
print(a[1:4, :])
print('-------------')
print(a[:, 0:2])
print('-------------')
print(a[2, 3])

import numpy as np 
mat = np.random.randint(1,30, size = (5,4))
print(mat)
print()
print(mat[0]) # first row
print()
print(mat[:, :3]) # any 3 columns
print()
print(mat[1:4,:]) # access 2-4 rows
print()
print(mat[:, [0,1]]) # access 1 & 2 columns
print()
print(mat[2,3]) # access element in 3rd row 4th column

#NumPy: Basic Statistics - Data Analysis(1st know ur data)
print(np.mean(a[:,0]))
print(np.median(a[:,0]))
#print(np.mode(a[:,0]))   #AttributeError: module 'numpy' has no attribute 'mode'
print(np.corrcoef(a[:,0], a[:,1])) #to check if they are co-related
print(np.std(a[:,0])) #to check standard deviation

==================================PANDAS==========================

import pandas as pd
print(pd.__version__)

my_data=[10,20,30]
pd.Series(my_data)
#Series arranges as Labels : Data column . so you can access like a dictionary.

labels=['a','b','c']
pd.Series(data=my_data,index=labels)

d={'a':10,'b':20,'c':30}
pd.Series(d)

ser1=pd.Series([1,2,3,4],['USA','GERMANY','USSR','JAPAN'])
ser2=pd.Series([8,2,5,4],['USA','ITALY','USSR','JAPAN'])

ser1

ser2

ser1+ser2

ser1['GERMANY']

print(ser1.nbytes)

ser2=pd.Series([8,2,'hello',4],['USA','ITALY','USSR',1])
ser2

pandas series are homogenous, pandas data sructures are heterogenous


data = {'Name': ['Lisa', 'Shahrukh', 'Rohan', 'Michael'],
        'Age': [20, 21, 19, 18]}
# Create DataFrame
df = pd.Series(data)

# Print the output.
print(df)

df = pd.DataFrame(data)
print(df)
#as we can see for the same data given,  data frame is more organised than series



import pandas as pd
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 22],
    'City': ['New York', 'London', 'Paris']
}
df = pd.DataFrame(data, columns=['Age', 'Name', 'City']) # Specify desired order
print(df)

create a data frame having your name, company name, skills, experience

import pandas as pd 
company_data = {
    'Name': ['Ruma', 'Rima', 'Roma', 'Rina'],
    'Company' : ['TCS', 'Infosys', 'Wipro', 'CTS'],
    'Age' : [24, 26, 32, 40],
    'Experience' : [2.3, 4, 7, 10]
}
company_df = pd.DataFrame(company_data)
print(company_df)

import pandas as pd
dic={'name':["Vaishali","Nandhini","Priya","Cheshvika"],
    'company':["tcs",'bnb',"tcs",'tcs'],
    'skill':['python','python','python','python'],
    "exp":[10,7,8,4]
}
emp=pd.DataFrame(dic)
print(emp)

import numpy as np 
import pandas as pd
from numpy.random import randn
np.random.seed(101) 
#seed makes sure we get same random numbers. just a fixed number to tell to genrate same set of fixed numbers . 
#It can be 101 or 90 or 40(if we dont use this statement , we get diff data frames)
df=pd.DataFrame(randn(5,4),['a','b','c','d','e'],['w','x','y','z']) #syntax pd.DataFrame(data=,index,column....)
df

df

df['w']

df.loc['a']

df['new']=df['w']+df['z']

df

add a new row by adding row & rowd

df.loc['new_R'] = df.loc['b'] + df.loc['d']

df

#for rows axis=0, columns axis=1
#Dropping Columnss by giving axis=1
df.drop('new',axis=1,inplace=True) # this removes permanently

df

df.drop('z',axis=1) 

df

import pandas as pd
df = pd.read_csv('data.csv')
print(df)

Garbage in leads to garbbage out
Bank of america - customers data using BOA banking service

Using the solutions given in the chat window, pleas clean the above dataset
subhradeep    -> Good
ankit
hanumanth
selva v
Arun U
Bharat
Priyanka K
Muskan
Arun V

import pandas as pd
df = pd.read_csv("data.csv")
print("Original Data:")
print(df)
x = df["Calories"].mean()
df["Calories"] = df["Calories"].fillna(x)
df["Date"] = df["Date"].astype(str).str.replace("'", "", regex=False)
df["Date"] = pd.to_datetime(df["Date"], format="%Y/%m/%d", errors="coerce")
df.dropna(subset=["Date"], inplace=True)
df.loc[7, "Duration"] = 45
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120
print("\nDuplicate Rows Only:")
print(df[df.duplicated()])
df.drop_duplicates(inplace=True)
print("\nCleaned Data:")
print(df)

import pandas as pd
df = pd.read_csv("data.csv")
print("UNCLEANED DATASET")
print(df)
clean_df = df.copy()
clean_df.drop_duplicates(inplace = True)
for column in clean_df.columns:
    if clean_df[column].dtype == "object":
        clean_df[column].fillna(clean_df[column].mode()[0], inplace = True)
    else:
        clean_df[column].fillna(clean_df[column].mean(), inplace = True)
print("\n CLEANED DATASET")
print(clean_df)

import pandas as pd
df = pd.read_csv("data.csv")
print(df.isnull().sum())
df.dropna(inplace=True)
df=df.drop_duplicates()
df['Date'] = pd.to_datetime(df['Date'],errors = 'coerce')
print(df)
# mean_cal = df['Calories'].mean()
# df['Calories'].fillna(mean_cal,inplace=True)
# print(df)

df.columns

import pandas as pd
df = pd.read_csv('data.csv')
print(df.head())
print("----")
df.drop_duplicates(inplace=True)
numeric_cols = ['Duration', 'Pulse', 'Maxpulse', 'Calories']
for col in numeric_cols:
    df[col].fillna(df[col].median(), inplace=True)
df['Date'] = pd.to_datetime(df['Date'])
df.dropna(subset=['Date'], inplace=True)
df.loc['df['Duration'] == 450, 'Duration'] = 45
df = df[df['Pulse'] <= df['Maxpulse']]
df.reset_index(drop=True, inplace=True)
print(df.info())
print(df.describe())
print(df.head())
df.to_csv("cleaned_data.csv", index=False)

import pandas as pd 
csv_df = pd.read_csv('data.csv')
# print(csv_df)
 
without_duplicate_df = csv_df.drop_duplicates(subset = None, keep = 'first', inplace = False)
print(len(without_duplicate_df))
# print(without_duplicate_df)
 
without_na_df = without_duplicate_df.dropna()
# print(without_na_df)
print(len(without_na_df))
 
without_na_df['Date'] = pd.to_datetime(without_na_df['Date'], format = 'mixed').dt.strftime('%Y/%m/%d')
# print(without_na_df)
 
without_na_df = without_na_df[without_na_df['Duration'] <= 60]
print(len(without_na_df))
 
without_na_df.to_csv('Filtered_data.csv')
