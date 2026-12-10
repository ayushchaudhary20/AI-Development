from student_manager import StudentManager

manager = StudentManager()

students = [
    {"name": "Ayush", "age": 22, "marks": 85},
    {"name": "Rahul", "age": 23, "marks": 75}
]

# manager.save_student(students)
manager.add_student()
student = manager.load_students()
print(student)