student = ((('Alice', 88), ('Bob', 75), ('Charlie', 92)))
sorted_students = sorted(student, key=lambda student: student[1], reverse=True)
print(sorted_students)