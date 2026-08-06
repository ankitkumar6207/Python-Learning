# A string is a sequence of characters. In Python, strings are enclosed within single (') or 
# double ("") or triple (""") quotation marks.

# Types of Function Arguments 
# A formatted string in Python is a way to insert variables or expressions inside a string. It allows you to format the output in a readable and controlled way. 
#There are multiple ways to format strings in Python: 


# 1. Old-style formatting (% operator)
# 2. str.format() method
# 3. F-strings (formatted string literals)
# 4. coma method print('hello',name,age)  # it will print with space between them
# 5. + method :  print('hello '+a) #str() required when using string & integer 


# Old-style formatting (% operator)This approach uses the % operator and is similar to string formatting in languages like C.
name = "Madhav"
age = 16
print("My name is %s and I’m %d." % (name, age))
# %s, %d are placeholders for strings and integers


# Formatted String - str.format() 
# str.format() method
# In Python 3, the format() method is more powerful and flexible than the old-style %
# formatting

name = "Madhav"
age = 16
print("My name is {} and I’m {}.".format(name, age))
# You can also reference the variables by index or keyword:
print("My name is {0} and I’m {1}.".format(name, age))
print("My name is {name} and I’m {age}.".format(name="Madhav", 
age=28))

# Formatted String – F-strings
# F-strings (formatted string literals)
# In Python 3.6, F-strings are the most concise and efficient way to format strings. You 
# prefix the string with an f or F, and variables or expressions are embedded directly within 
# curly braces {}

name = "Madhav"
age = 16
print(f"My name is {name} and I’m {age}.")
# You can also perform expressions inside the placeholders:
print(f"In 5 years, I will be {age + 5} years old.")


# Escape Characters 
# \t  :for tab 
# \n :for new line
#\t    \n     
# \\   
#  \'   
#  \"

#input 
# input() :  1.strings : input()
#            2.float   : float(input())
#            3.intger  : int(input())
#            4.complex : complex(input)())
#            5.boolean :bool(input())



# String functions to process strings
# 1.capitalize()		2.upper()  
# 3.Lower			    4.title()
# 5.find()			6.index()
# 7.count()			8.isalpha()
# 9.isdigit()		    10.islower()
# 11.isupper()



