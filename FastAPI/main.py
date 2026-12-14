from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

@app.get('/')
def home():
    return {"message" : "Welcome to home"}

@app.get('/about')
def about():
    return {
    "name": "Ayush",
    "role": "Full Stack AI Developer"
}

@app.get('/contact')
def contact():
    return {
    "email": "ayush@example.com",
    "message": "Contact us"
}

@app.get('/student')
def student():
    return {
    "students": [
        {"id": 1, "name": "Ayush", "marks": 85},
        {"id": 2, "name": "Rahul", "marks": 90}
    ]
}


class students(BaseModel):
    id: int
    name: str
    mark: float

@app.post("/students")
def add_student(student: students):
    return {
        "message": "student added successfully",
        "student": student
    }    


class employees(BaseModel):
    id: int
    name: str
    department: str
    salary: float

@app.post("/employ")
def add_employ(employ: employees):
    return {
        "message": "employ added successfully",
        "student": employ
    }  

class Employees(BaseModel):
    salary: float

@app.put("/employees/{employee_id}")
def update_employee(employee_id: int,employee:Employees):
    return {
        "message": "Employee updated successfully",
        "employee_id": employee_id,
        "employee": employee
    }

@app.delete("/student/{student_id}")
def delete_student(student_id: int):
    return {
        "message": "Student deleted successfully",
        "employee_id": student_id
    }

@app.get('/product')
def product(category:str, min_price:float):
    return {
    "category": category,
    "price": min_price
}


@app.get("/employees")
def employee(department:str,city: str = "Chandigarh" ,min_salary:float = 10000):
    return {
        "message": "Employee updated successfully",
        "department": department,
        "city": city,
        "salary": min_salary
    }