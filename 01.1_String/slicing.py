# Important 
# whenever we are accessing the elements from any string or list then the 
# flow is from LEFT TO RIGHT (step is 1) but if you want to change it then just add a negative step into it (step -1) flow will be RIGHT TO LEFT 


#String Indexing
# You can access individual characters in a string using their index. Python uses zero-based indexing, meaning the first character has an index of 0. Index: Position of the character.
# Syntax:
# string[Index_Value]

# String Indexing – Positive & Negative Index
# negative indexing starts from -1 and from end of the string.



# String Slicing
# Slicing in Python is a feature that enables accessing parts of the sequence. String slicing allows you to get subset of characters from a string using a specified range of indices.
# Syntax:
# string[start : end : step]

name = "MADHAV"
name[0:1] = name[:1] = 'M' # first char 
name[0:2] = name[:2] = 'MA' # first 2 chars 
name[2:5] = 'DHA' # third to fifth chars
name[5:] = name[-1:] = 'V' # last char
name[4:] = name[-2:] = 'AV' # last 2 chars 
name[0:5:2] = name[0::2] = 'MDA' # every second chars 
name[1:-1] = 'ADHA' # exclude first & last chars
name[:] = name[::] = 'MADHAV' # all chars
name[::-1] = 'VAHDAM' # reverse the string

