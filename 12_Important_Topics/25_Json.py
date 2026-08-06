#serialization 
# JSON
# pickling and unpickling 
# meta classes 


class printSomething(Exception):
    pass

try:
    a = 10/0

except Exception as e:
    raise printSomething("cant devide by zero") from e


