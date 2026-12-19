def get_wheather(temp):
    if temp < 20 :
        return "cold"
    else:
        return "hot"

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a/b