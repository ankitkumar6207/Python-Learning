# There are two types of variables in Python: local and global. A local variable is defined within a function and can only be accessed within that function. A global variable is defined outside of any function and can be accessed from anywhere in the code.

# if i use global only then that local variable become global but we can not define local variable then.

#1 >>global
mobile='apple'  #global
def device():
    global mobile  #by using global, even the local variable becomesglobal 
    mobile='vivo'
    print(f'am using {mobile} phone')
print(f'i created flyer using {mobile} phone')
device()
print(f'i created flyer using {mobile} phone')


#2 >> globals()[]if i want to use local and global both 
mobile='apple'  #global
def device():
    globals()['mobile']='samsung' #public or global variable
    mobile='vivo' #local variable accessible only to function a()
    print(f'am using {mobile} phone')
    print(f'am using {globals()['mobile']} phone')
print(f'i created flyer using {mobile} phone')
device()
print(f'i created flyer using {mobile} phone')


# print(globals())
