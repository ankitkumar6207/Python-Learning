# if i am using inner function then i need to call that function inside the outer function otherwise it will not work.

import math
#global
city='india'
def greet():
#enclosing
    #city='karnataka'
    def hello():
        #local
        #city='bangalore'
        print(f'i am in {city}')
        print(math.pi)
    hello()


greet()  #Through greet i am calling hello() which is inner function

math.e