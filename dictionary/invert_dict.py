student = {
    "name": "Ankith",
    "age": 26,
    "branch": "CSE"
}

inverted_student = {}

for key, value in student.items():
    inverted_student[value] = key

print(inverted_student)