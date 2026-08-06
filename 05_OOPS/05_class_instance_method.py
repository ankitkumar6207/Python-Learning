# Can an instance method access class variables?
# ✅ Yes.
# Instance methods can access both:
#     Class variables
#     Instance variables

class Student:
    college = "KIIT"
    def show(self):
        print(self.college)   # or Student.college

s1 = Student()
s1.show()

# Can a class method access instance variables?
# ❌ No, not directly.

# A class method only receives cls (the class), not self (an object), so it has no way to know which object's name or age you want. It can only access instance variables if you explicitly pass an object to it. 

class Person:
        counter=0
        def __init__(self,a='ravi',b='male'):
                self.name=a		
                self.gender=b
                Person
                Person.counter=Person.counter+1
            
        def showinfo(self):
            #this function without @classmethod can be called only with object not class name
                print('name:',self.name)
                print('gender:',self.gender)     
            
        @classmethod    
        #any method with decorator @classmethode becomes a class method
        def show_the_count(cls):  
                 #even if cls is written as clp it works its just a variable of calssmethod
                 #this function with @classmethod can be called either with object/class name
                print('number of objects created so far:',cls.counter)
                print('my name is milestone')
Person.show_the_count()
# Person.showinfo() #error
s1=Person()
s2=Person()
s1.show_the_count()



# class method : used to work with class variable and modify it without creating an object of the class.  
# it uses cls instead of self  
# we can call class method with class name or object also but we can call instance method only with object not class name


class Student:
    college = "KIIT"
    @classmethod
    def show_college(cls):
        print(cls.college)
    def show(self):
        Student.college = "Hello"
        print(Student.college)   # or Student.college

Student.show(Student()) 
Student().show_college()  # Output: KIIT 


# class method is not only used to modify the class varialble but it can also be used to access the class variable and print it without creating an object of the class.

class Student:
    school = "ABC School"
    @classmethod
    def change_school(cls, new_name):
        cls.school = new_name

Student.change_school("XYZ School")

print(Student.school)   # XYZ School



