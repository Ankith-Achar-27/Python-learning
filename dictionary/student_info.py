student = {
    'name' : 'Agasthya',
    'age' : 24,
    'branch': 'Computer Science',
    'cgpa' : 9.5
}

print(student.get('name'))
print(student.values())
print(student)
print(student.keys())

student['college'] = 'Malnad college of engineering'
print(student)

student.update({'branch':'CSE'})
print(student)

if "age" in student:
    print("Age exists")