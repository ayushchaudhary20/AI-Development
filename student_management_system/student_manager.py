import json

class StudentManager:
    def __init__(self):
        self.filename = "student.json" 

    def load_students(self):
        try:
            with open(self.filename, "r") as file:
                students = json.load(file)
                return students
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []


    def save_student(self, student):
        try:
            with open(self.filename, "w") as file:
                json.dump(student, file, indent=4)
                print(f"Students saved successfully")

        except TypeError as error:
            print(f"Error is {error}")   

    def add_student(self):
        students = self.load_students()

        try:
            name = input("Enter the name:")
            age = int(input("Enter the age:"))
            marks = float(input("Enter the marks:"))

            if age < 0:
                raise ValueError("Age must be greater than 0")
            if marks < 0 or marks > 100:
                raise ValueError("Marks must be in between 0 and 100")

            student = {"name" : name,
                       "age" : age,
                       "marks" : marks}

            students.append(student)

            self.save_student(students)

        except ValueError as error:
            print("Invalid Input")

