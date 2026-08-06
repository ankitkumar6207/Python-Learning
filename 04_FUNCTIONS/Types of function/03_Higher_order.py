#Higher order function : In Python, a higher-order function is a function that either accepts one or more functions as parameter, returns a function as its result, or does both.

#1.assigning 1 function to other just like assigning variables
def hello():
    return "World!"

greet = hello
print(greet())
print(greet)  #calling function w/t paranthesis returns only address. with () retur ns data

del hello
print(greet()) #prints world 
print(hello()) #throws error



#2.calling one function within other function
 #inner funciton cannot be called outside directly. it has to be called only through outermost function
def parents(age):
    print(' parent are coming!')
    def grandparents():  
        return ' Here the grandparents() are coming!'
    def kids():   
        return ' Here the kids() are coming'
    #print(" i am going to return a function !")
    if age>=90:
        return grandparents()
    else:
        return kids()
    
parents(50)  #prints kids


#3.Passing Function as an argument just like how we pass variables as arguments
def java_func():
	return 'java code runing throug python function here'
    
def python_func(other_language):
	print('python code runs here!')
	print(other_language())
     
     
python_func(java_func)


#4.Now let us design a manual decorator without using @ by combining above 3 concepts
def new_decorator(old_house):       #new items
	def wrap_func():
		print("some extra code, before the original function,yet to be renovated") #print1
		old_house()
		print("some extra code, after the original function & its renovated") #print4
	return wrap_func		#returning function like variables

    
def func_needs_decoration():     #old house
	print("i want to be decorated:!")       #print2
	print("yes i finished my work") 

decorated_func = new_decorator(func_needs_decoration)	
decorated_func()

