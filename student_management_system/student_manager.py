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

    def view_students(self):
        students = self.load_students()

        if not students:
            print(f"No Student found")
            return 

        for index, student in enumerate(students, start=1):
            print(f"Student {index}")
            print(f"Name {student['name']}")
            print(f"Age {student['age']}")
            print(f"Marks {student['marks']}")


    def search_student(self):
        name = input("Enter name to serach")

        students = self.load_students()

        for student in students:
            if student["name"].lower() == name.lower():
                return student
        
        print(f"Student not found")
        return None

    def update_student(self):
            name = input("Enter name to serach")
    
            students = self.load_students()
    
            for student in students:
                if student["name"].lower() == name.lower():
                    try:

                        marks = input("Enter the new marks")
                        if int(marks) < 0 or int(marks) > 100:
                            raise ("Marks should be in between 0 to 100")

                        student["marks"] = marks
                        self.save_student(students)
                        return None
                    except ValueError as error:
                        print(f"Invalid input: {error}")
                        return
            print(f"Student not found")
            return None

    def delete_student(self):
        name = input("Enter name to serach")
        
        students = self.load_students()
        
        for student in students:
            if student["name"].lower() == name.lower():
                students.remove(student)
                self.save_student(students)
                print(f"Student deleted Successfully") 
                return None
            print(f"Student not found")
            return None

        self.view_students()

    def calculate_average(self):
        students = self.load_students()

        total = sum(int(student["marks"]) for student in students)
        average= total/len(students)
        return average


