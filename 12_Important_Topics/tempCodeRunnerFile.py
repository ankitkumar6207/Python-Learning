class Hello:
    name = "Ankit"
    id = 23 

obj = Hello()
obj.location = "Benglore"
print(obj.location)
print(obj.__dict__)
print(Hello.__dir__)
print(dir(Hello))