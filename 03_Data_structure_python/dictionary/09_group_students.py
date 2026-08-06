# 10. Group Students by Grade

students={

'Ankit':'A',

'Rahul':'B',

'Amit':'A',

'Neha':'C'
}

result={}

for student,grade in students.items():

    result.setdefault(grade,[]).append(student)

print(result)

# method 2 
result={}

for student,grade in students.items():

    if grade not in result:
        result[grade]=[]

    result[grade].append(student)

print(result)