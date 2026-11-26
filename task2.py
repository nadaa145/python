students = [
    {"name": "Ali", "grade": 85},
    {"name": "Sara", "grade": 95},
    {"name": "Omar", "grade": 70},
    {"name": "Mona", "grade": 90}
]

for s in students:
    print(s["name"])
total = 0
for s in students:
    total = total + s["grade"]
print("Avg:", total / len(students))

top = students[0]
for s in students:
    if s["grade"] > top["grade"]:
        top = s
print("Top:", top["name"], top["grade"])

for s in students:
    if s["grade"] > 80:
        print("Above 80:", s["name"], s["grade"])

def get_grade(student):
    return student["grade"]

students.append({"name": "Youssef", "grade": 88})
print("List:", students)