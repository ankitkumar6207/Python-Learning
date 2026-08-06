# MRO (Method Resolution Order) is the order in which Python searches classes for a method or attribute.

# MRO (Method Resolution Order) is the order in which Python searches classes for methods and attributes. It is especially important in multiple inheritance because it determines which method is called when the same method exists in multiple parent classes. super() also follows the MRO.

# super() calls the parent class.
# ❌ That's not always true.

# The correct statement is:
# super() calls the next class in the MRO (Method Resolution Order).

# If Python can't find a method in the current class, where should it look next? : MRO answers this question 

# Why do we need MRO?
#     Imagine there are multiple parent classes.
#     Which parent's method should Python call?
#     Without MRO, Python would be confused.  


# in MRO the execution of class level is bottom to up and in the calling classes the execution level is left to right 

class Father:
    def speak(self):
        print("Father")
class Mother:
    def speak(self):
        print("Mother")
class Child(Father, Mother):
    pass

c = Child()
c.speak() #output: Father # here where it will go , which class , it is handled by MRO


# Child
#  ↓
# Father
#  ↓
# Mother
#  ↓
# object

#change the order 
class Child(Mother, Father):
    pass

print(Child.mro())
# ClassName.mro()
# ClassName.__mro__

# can super() always calls the parent class 
# No. super() calls the next class in the Method Resolution Order (MRO), not necessarily the direct parent. This is especially important in multiple inheritance, where it ensures that each class in the hierarchy is called in the correct order without duplication.




class A:

    def show(self):
        print("A")


class B(A):

    def show(self):
        print("B")
        super().show()


class C(A):

    def show(self):
        print("C")
        super().show()


class D(B, C):

    def show(self):
        print("D")
        super().show()


obj = D()
obj.show()

print(D.mro())
print(D.__mro__)

[D, B, C, A, object]


# Q) how can i call the show method of C without changing the MRO order ?
# Yes, but you should not use super() for that.

# super() always follows the MRO.
# You cannot tell super() to skip B and go directly to C.
# we can directly call C method 
class D(B, C):
    def show(self):
        print("D")
        C.show(self)

# Which approach should you use?
# ✅ Use super() in normal object-oriented code, especially when designing classes meant to cooperate in multiple inheritance.

# ⚠️ Call C.show(self) directly only when you intentionally want to bypass the MRO and you understand the consequences. This is much less common in well-designed Python code.




# Undersntand this , very important in oops concepts 
class A:
    # pass
    def show(self):
        print("class A")
        # super(A,self).show()
        
class B(A):
    # pass
    def show(self):
        print("CLass B")
        super().show()
        super(A,self).show() #2nd way of using super  
        
class C:
    def show(self):
        print("Class C")
    
class D(B,C):
    pass
     #def show(self):
         
         #print("CLass D")
         #print(self)
         #C.show(self) # 1st way we can use to skip mro and print the other class method but it must be inside one method
        
obj = D()
obj.show() # 1st way to call method
#D.show(obj) # 2nd way to call a method
#obj2 = D()
#D.show(obj2)
print(D.__mro__)



# Discussed topics: MRO, instance method, class method, calling instance method using classname, encapsulation, function as an object,

# how can we fetch the private variable without using getter or without using name mangling 
# shared procedure



# you can access private variable using name mangling 
# __balance = 9
# obj = Class()
# print(obj._class__balance)
# print(Class._Class__balance)




