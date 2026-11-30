# user = { "name" : "Ayush",
#           "Email" : "ayush@example.com",
#            "age" : 25 , 
#            "skills" : ["Python", "JavaScript", "SQL", "Java", "Git"],
#             "is_active" : True}


# print(user["name"])

# for skill in user["skills"]:
#     print(skill)


# numbers = [10, 15, 20, 25, 30, 35, 40]
# for num in numbers:
#     if num % 2==0:
#         print(f"{num} is even")

# for num in numbers:
#     if num >20:
#         print(f"{num} is greater than 20")
# result=0
# for num in numbers:
#     result= result + num

# print(f"The sum of all the numbers is: {result}")

# for num in numbers:
#     result= max(numbers)

# print(f"The maximum number is: {result}")


# documents = [
#     {"id": 1, "name": "Python.pdf", "pages": 20},
#     {"id": 2, "name": "FastAPI.pdf", "pages": 35},
#     {"id": 3, "name": "RAG.pdf", "pages": 50},
#     {"id": 4, "name": "LLM.pdf", "pages": 15}
# ]

# for doc in documents:
#     print(f"Documnent nameL {doc['name']}")

# for doc in documents:
#     if doc["pages"] > 20:
#         print(f"{doc['name']} has more than 20 pages")
# pages=0
# for doc in documents:
#     pages= pages + doc["pages"]

# print(f"the total number of pages in all documents is {pages}")
# result=0
# for doc in documents:
#     if doc["pages"] > result:
#         result= doc["pages"]

# # result = max(doc["pages"] for doc in documents)
# print(f"The document with the maximum number of pages is {result}")




# skills = [
#     "Python", "Java", "Python",
#     "React", "JavaScript", "React"
# ]

# unique_skills = set(skills)
# print(f"The unique skills are: {unique_skills}")

# print(f"The count of unique skills is {len(unique_skills)}")

# sorted_skills = sorted(skills)
# print(f"The sorted skills are: {sorted_skills}")



# students = [
#     {"name": "Rahul", "marks": 85},
#     {"name": "Aman", "marks": 65},
#     {"name": "Priya", "marks": 92},
#     {"name": "Rohit", "marks": 45}
# ]

# for student in students:
#     if student["marks"] > 70:
#         print(f"{student}")

# average_marks = sum(student["marks"] for student in students)/ len(students)
# print(f"The average marks of the students is : {average_marks}")

# for student in students:
#     if student["marks"] == max(student["marks"] for student in students):
#         student_with_max_marks = student

# print(f"The student with the maximum marks is {student_with_max_marks}")


# documents = [
#     {"id": 1, "name": "Python.pdf", "pages": 20},
#     {"id": 2, "name": "FastAPI.pdf", "pages": 35},
#     {"id": 3, "name": "RAG.pdf", "pages": 50},
#     {"id": 4, "name": "LLM.pdf", "pages": 15}
# ]


# for doc in documents:
#     if doc["pages"] > 25:
#         print(f"{doc['name']} has more than 25 pages")

# Total_pages= sum(doc["pages"] for doc in documents)
# print(f"The total number of pages in all documents is {Total_pages}")

# average_pages = Total_pages/ len(documents)
# print(f"The average number of pages in all documnents is {average_pages}")

# docs =[]

# for doc in documents:
#     docs.append(doc["name"])

# print(f"New list containing all the documents names is {docs}")


# cube = lambda x: x**3
# print(f"{cube(3)}")

# sum = lambda x,y: x+y
# print(f"{sum(5,10)}")

# numbers = [5, 12, 3, 20, 8, 15]

# num = list(filter(lambda x: x > 10, numbers))
# print(f"Numbers greater than 10: {num}")



# numbers = [2, 4, 6, 8, 10]

# square = map(lambda x: x**2, numbers)
# print(f"{list(square)}")

# names = ["ayush", "rahul", "priya", "aman"]

# uppercase = map(lambda x: x.upper(), names)
# print(f"{list(uppercase)}")

# marks = [45, 78, 90, 32, 67, 88, 25]
# result= filter(lambda x:x>=70,marks)
# print(f"{list(result)}")

# numbers = [5, 10, 15, 20, 25, 30]

# result =list(filter(lambda x: x>10, numbers))
# print(f"{result}")

# squares = map(lambda x: x**2, result)
# print(f"{list(squares)}")
# from functools import reduce
# numbers = [2, 3, 4, 5]

# product = reduce(lambda x,y: x*y, numbers)
# print(f"{product}")

# numbers = [10, 20, 30, 40, 50]

# add = reduce(lambda x,y: x+y, numbers)
# print(f"{add}")

# numbers = [2, 5, 8, 10, 12, 15, 20]

# result = reduce(lambda x,y: x+y, map(lambda x:x**2, filter(lambda x:x>5, numbers)))
# print(f"{result}")


class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display(self):
        print(f"Name: {self.name} Emplyee ID: {self.employee_id} Salary: {self.salary}")

employee1 = Employee("Ayush00", 1, 50000)
employee2 = Employee("Siddhant", 2, 60000)

employee1.display()
employee2.display()


class Calculator:
    def add(self, a , b):
        return a + b

    def subtract(self, a ,b):
        return a - b
    def multiply(self, a , b):
        return a * b

    def divide(self, a , b):
        if b !=0:
            return a / b
        else:
            return "Error: Division by zero is not allowed."

result = Calculator()

print(f"Addition: {result.add(10,5)}")
print(f"Subtraction: {result.subtract(10,5)}")
print(f"Multiplication: {result.multiply(10,5)}")
print(f"Division: {result.divide(10,5)}")


class Document:
    def __init__(self, name, pages, file_type):
        self.name = name
        self.pages = pages
        self.file_type = file_type

    def display_info(self):
        print(f"Document Name: {self.name} Pages: {self.pages} File Type: {self.file_type}")

doc1= Document("Python.pdf", 120, "PDF")
doc2= Document("FastAPI.pdf", 85, "PDF")
doc3= Document("RAG.pdf", 60, "PDF")
doc1.display_info()
doc2.display_info()
doc3.display_info()

