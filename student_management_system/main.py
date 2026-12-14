from student_manager import StudentManager

manager = StudentManager()

students = [
    {"name": "Ayush", "age": 22, "marks": 85},
    {"name": "Rahul", "age": 23, "marks": 75}
]

# manager.save_student(students)
# manager.add_student()
# student = manager.load_students()
# print(student)

# student = manager.search_student()
# if student:
#     print(student)

# manager.update_student()
# manager.delete_student()
# result=manager.calculate_average()
# print(f"Average number is: {result}")



from student_manager import StudentManager

manager = StudentManager()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average Marks")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_student()

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        result = manager.search_student()
        if result:
            print(result)

    elif choice == "4":
        manager.update_student()

    elif choice == "5":
        manager.delete_student()

    elif choice == "6":
        average = manager.calculate_average()
        print(f"Average Marks: {average}")

    elif choice == "7":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")

