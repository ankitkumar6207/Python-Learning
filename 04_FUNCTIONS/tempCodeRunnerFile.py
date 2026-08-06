names = ["Ankit", "Rahul", "Aman"]
marks = [90, 80, 85]
hel = list(zip(names,marks))
print(hel)
for name, mark in zip(names, marks):
    print(name, mark)