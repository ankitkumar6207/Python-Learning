# __anything__ these methods are also called magic method 

# The __init__ Method (Constructor) 
# Whenever we create/construct an object of a class, there is an inbuilt method __init__ which is automatically called to initialize attributes. 

# The self parameter is a reference to the current instance of the class, and is used to access variables that belong to the object.
# Example


class Student:
 def __init__(self, name, grade):
    self.name = name
    self.grade = grade
# Initialize object with attributes


student1 = Student("Madhav", 10)
print(student1.name) # Output: Madhav



class Person:
    def __init__(self,a='ravi',b='male'): #we cant access a & b outside . they should be referred as name & gender
        self.name= a	#a is formal & name is actual argument
        self.gender= b
        print(' i am magic ')

    def showinfo(self):
        print('name:',self.name)  #here self.name is like class variable where as a is local varaible of funciton init
        print('gender:',self.gender)

obj2=Person()
obj2.showinfo()
print('==================')
obj3=Person('nida','female')
obj3.showinfo()





#Destructors are used to destroying the object’s state.
#memory leak/stack overflow/system crashing/ if dynamic memory allocation is not handled properly

class A(object): 
    def __init__(self): 
        self.str1 = 'PrepInsta'
        print('Object Created' , self.str1) 

    def __del__(self): #
        print('DEstructor is called Manually')
        #this will not be printed in JN as program has not ended.but when rerun it prints

    def show(self):
        print(f'using constructors & destructors {self.str1}')
        
ob1=A()   #Object Created PrepInsta
ob1.show()
del ob1

# destructor taking care of garbage collection



