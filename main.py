# ------------------------------Basisc Python ------------------------------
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

# --------------------------Lambda, Filter, Map, Reduce --------------------------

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

# --------------------------------Classes and Objects -------------------------------
# class Employee:
#     def __init__(self, name, employee_id, salary):
#         self.name = name
#         self.employee_id = employee_id
#         self.salary = salary

#     def display(self):
#         print(f"Name: {self.name} Emplyee ID: {self.employee_id} Salary: {self.salary}")

# employee1 = Employee("Ayush00", 1, 50000)
# employee2 = Employee("Siddhant", 2, 60000)

# employee1.display()
# employee2.display()


# class Calculator:
#     def add(self, a , b):
#         return a + b

#     def subtract(self, a ,b):
#         return a - b
#     def multiply(self, a , b):
#         return a * b

#     def divide(self, a , b):
#         if b !=0:
#             return a / b
#         else:
#             return "Error: Division by zero is not allowed."

# result = Calculator()

# print(f"Addition: {result.add(10,5)}")
# print(f"Subtraction: {result.subtract(10,5)}")
# print(f"Multiplication: {result.multiply(10,5)}")
# print(f"Division: {result.divide(10,5)}")


# class Document:
#     def __init__(self, name, pages, file_type):
#         self.name = name
#         self.pages = pages
#         self.file_type = file_type

#     def display_info(self):
#         print(f"Document Name: {self.name} Pages: {self.pages} File Type: {self.file_type}")

# doc1= Document("Python.pdf", 120, "PDF")
# doc2= Document("FastAPI.pdf", 85, "PDF")
# doc3= Document("RAG.pdf", 60, "PDF")
# doc1.display_info()
# doc2.display_info()
# doc3.display_info()

# -------------------------------Inheritance -------------------------------


# class Person:
#     def introduce(self):
#         print("I am a person")


# class Employee(Person):
#     def work(self):
#         print("I am working")


# emp = Employee()
# emp.introduce()  # Parent method
# emp.work()       # Child method


# class Father:
#     def father_skill(self):
#         print("Father: Programming")


# class Mother:
#     def mother_skill(self):
#         print("Mother: Communication")


# class Child(Father, Mother):
#     def child_skill(self):
#         print("Child: Problem Solving")


# child = Child()
# child.father_skill()
# child.mother_skill()
# child.child_skill()


# class Vehicle:
#     def start(self):
#         print("Vehicle started")


# class Car(Vehicle):
#     def drive(self):
#         print("Car is driving")


# class ElectricCar(Car):
#     def charge(self):
#         print("Electric car is charging")


# tesla = ElectricCar()

# tesla.start()
# tesla.drive()
# tesla.charge()



# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# class Employee(Person):
#     def __init__(self, name, age, salary):
#         super().__init__(name, age)
#         self.salary = salary

#     def display(self):
#         print(f"Name: {self.name} Age: {self.age} Salary: {self.salary}")


# emp = Employee("Ayush", 25, 50000)
# emp.display() 

# class Animal:
#     def sound(self):
#         print(f"Animal makes a sound")


# class Dog(Animal):

#     def sound(self):
#         print(f"Dog barks")


# animal = Animal()
# dog = Dog()
# animal.sound()
# dog.sound()


# class CreditCard:
#     def pay(self):
#         print(f"Payment made by Credit card")

# class UPI:
#     def pay(self):
#         print(f"Payment made by UPI")

# class NetBanking:
#     def pay(self):
#         print(f"Payment made by net banking")


# payment = [CreditCard(), UPI(), NetBanking()]

# for method in payment:
#     method.pay()


# class BankAccount:
#     def __init__(self,balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited:{amount}. New Balance is:{self.__balance}")

#     def withdrawal(self, amount):
#             if amount > 0 and amount <= self.__balance:
#                 self.__balance -= amount
#                 print(f"Withdrawal:{amount}. New Balance is:{self.__balance}")
#             else:
#                 print(f"Insufficient balance or invalid amount. Current Balance is: {self.__balance}")

#     def get_balance(self):
#         return self.__balance


# Payment = BankAccount(1000)

# Payment.deposit(500)
# Payment.withdrawal(200)
# Payment.withdrawal(2000)
# Payment.get_balance()


# from abc import ABC, abstractmethod

# class Notification(ABC):
#     @abstractmethod
#     def send(self, message):
#         pass

# class EmailNotification(Notification):
#     def send(self, message):
#         print(f"Sending message via Email: {message}")

# class SMSNotification(Notification):
#     def send(self, message):
#         print(f"Sending message via SMS: {message}")

# message= SMSNotification()
# message.send("Hello")


# class Calculator:
#     def divide(self, a , b):
#        try:
#            return a/b
#        except ZeroDivisionError:
#            print(f"Error: Division by zero is not allowed.")
#        except TypeError:
#            print(f"Error: Invalid input type. Please provide numbers")

# result = Calculator()
# result.divide(10,0) 


# list= [10, 20, 30, 40, 50]

# index = int(input("Enter a number:"))

# try:
#     print(f"The value at index {index} is: {list[index]}")

# except IndexError:
#     print(f"Error: Index out of range. Please provide a valid index.")

# except ValueError:
#     print(f"Error: Invalid input type. Please provide an integer index.")


# number = int(input("Enter a number:"))

# if number < 0:
#     raise ValueError("Error: Marks cannot be negative.")

# elif number > 100:
#     raise ValueError("Error: Marks cannot be greater than 100.")

# else:
#     print(f"The marks is: {number}")





# def divide( a , b):
#     if b == 0:
#         raise ZeroDivisionError("Error: Division by zero is not allowed.")
#     elif a or b is not int:
#         raise ValueError("Error: Invalid input type. Please enter a number")
#     else:
#         return a/b


# a = int(input("Enter a number:"))
# b = int(input("Enter b number:"))
# divide(a,b)

# result = Calculator()
# result.divide(10,0) 


# import math
# import random
# import calculator
# print(f"{math.sqrt(81)}")
# print(f"{math.factorial(5)}")
# print(f"{math.ceil(5.5)}")
# print(f"{math.floor(5.5)}")


# student = ["Ayush", "Siddhant", "Ritik", "Nitish"]
# print(f"{random.choice(student)}")


# print(f"{calculator.add(20, 2)}")
# print(f"{calculator.subtract(20, 2)}")
# print(f"{calculator.multiply(20, 2)}")
# print(f"{calculator.divide(20, 2)}")



# from student_management import student_details, calculate_total, calculate_average 

# student_details("Ayush", "Python")
# calculate_total(85, 90, 95)
# calculate_average(85, 90, 95)



# def decorator(func):
#     def wrapper():
#         print("Starting Function")

#         func()

#         print("Finishing Function")

#     return wrapper

# @decorator
# def hello():
#     print("Hello World")

# hello()    


# def decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Starting Function")

#         result = func(*args, **kwargs)

#         print("Finishing Function")

#         return result

#     return wrapper

# @decorator
# def add(a, b):
#     return a+b
# print(f"The sum is {add(2, 3)}")


# import time 

# start = time.perf_counter()

# print("Program started")
# time.sleep(2)
# print("Processing...")
# time.sleep(3)
# print("Program Completed")

# end = time.perf_counter()
# print(f"Total execution time is {end-start} seconds")

# import datetime
# current = datetime.datetime.now()
# print(current)
# print(current.year)
# print(current.month)
# print(current.day)

# print(current.strftime("%d-%m-%y"))

# future = current + datetime.timedelta(days=30)
# print(future)


# fruits = ["Apple", "Banana", "Mango", "Orange"]

# itreator = iter(fruits)
# print(next(itreator))
# print(next(itreator))
# print(next(itreator))
# print(next(itreator))
# print(next(itreator))


# def count_numbers():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5

# result = count_numbers()

# print(next(result))
# print(next(result))
# print(next(result))
# print(next(result))

# print(next(result))

# print(next(result))


# def even_numbers():
#     for i in range(1,20):
#         if i % 2 == 0:
#             yield i

# for number in even_numbers():
#     print(number)


# number = (i for i in range(1,11) if i % 2 != 0)
# for num in number:
#     print(num)


students = [
    {"name": "Amit", "marks": 85},
    {"name": "Rahul", "marks": 32},
    {"name": "Neha", "marks": 65},
    {"name": "Rohit", "marks": 25}
]    

# def process_students(students):
#     student = filter(lambda x: x["marks"]>=40, students)
#     print(list(map(lambda x: x["name"], student)))

# def process_students(students):
#     for student in students:
#         try:
#             if student["marks"] >= 40:
#                 yield student["name"]
#         except KeyError:
#             print(f"Error: Missing 'marks' key for student {student}.")

# for name in process_students(students):
#     print(name)

from functools import wraps
import time

def execution_timer(func):
   @wraps(func)
   def wrapper(*args, **kwargs):
       start = time.perf_counter()
       result = func(*args, **kwargs)

       end = time.perf_counter() 

       print(f" Execution time{end-start:.6f}seconds")

       return result
   return wrapper




@execution_timer
def calculate_sum():
    total = 0

    for i in range(1000000):
        total += i

    return total


print(calculate_sum())   