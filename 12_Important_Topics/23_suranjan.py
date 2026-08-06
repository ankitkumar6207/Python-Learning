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
        super(A,self).show()
        
class C:
    def show(self):
        print("Class C")
    
class D(B,C):
    # pass
     def show(self):
         print("CLass D")
         print(self)
         C.show(self)

        
obj = D()
# obj.show()
D.show(obj)
obj2 = D()
D.show(obj2)
# print(D.__mro__)


