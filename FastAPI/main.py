from fastapi import FastAPI,HTTPException,Depends
from pydantic import BaseModel,Field
from sqlalchemy.orm import Session,joinedload
from db import test_connection,engine, Base,get_db
from model import Employee, Department
from schema import EmployeeCreate, EmployeeResponse,EmployeeUpdate,DepartmentCreate,DepartmentResponse,DepartmentUpdate,DepartmentwithEmployee,EmployeeBasicResponse,DepartmentPatch

app = FastAPI()

# @app.get('/')
# def home():
#     return {"message" : "Welcome to home"}

# @app.get('/about')
# def about():
#     return {
#     "name": "Ayush",
#     "role": "Full Stack AI Developer"
# }

# @app.get('/contact')
# def contact():
#     return {
#     "email": "ayush@example.com",
#     "message": "Contact us"
# }

# @app.get('/student')
# def student():
#     return {
#     "students": [
#         {"id": 1, "name": "Ayush", "marks": 85},
#         {"id": 2, "name": "Rahul", "marks": 90}
#     ]
# }


# class students(BaseModel):
#     id: int
#     name: str
#     mark: float

# @app.post("/students")
# def add_student(student: students):
#     return {
#         "message": "student added successfully",
#         "student": student
#     }    


# class employees(BaseModel):
#     id: int
#     name: str
#     department: str
#     salary: float

# @app.post("/employ")
# def add_employ(employ: employees):
#     return {
#         "message": "employ added successfully",
#         "student": employ
#     }  

# class Employees(BaseModel):
#     salary: float

# # @app.put("/employees/{employee_id}")
# def update_employee(employee_id: int,employee:Employees):
#     return {
#         "message": "Employee updated successfully",
#         "employee_id": employee_id,
#         "employee": employee
#     }

# @app.delete("/student/{student_id}")
# def delete_student(student_id: int):
#     return {
#         "message": "Student deleted successfully",
#         "employee_id": student_id
#     }

# @app.get('/product')
# def product(category:str, min_price:float):
#     return {
#     "category": category,
#     "price": min_price
# }


# @app.get("/employees")
# def employee(department:str,city: str = "Chandigarh" ,min_salary:float = 10000):
#     return {
#         "message": "Employee updated successfully",
#         "department": department,
#         "city": city,
#         "salary": min_salary
#     }

# class product(BaseModel):
#     name: str
#     price: float
    

# @app.post('/product/{product_id}')
# def product(product_id:int,category:str, min_price:float, product: product):
#     return {
#     "product id":product_id,    
#     "category": category,
#     "price": min_price,
#     "product": product
# }

# # class Employee(BaseModel):
# #     name: str = Field(min_length=3)
# #     age: int = Field(ge= 18, le=60)
# #     salary: float = Field(gt=0)
# #     department: str ="IT"

# @app.post("/validate")
# def employee(employee: Employee):
#     return {
#         "name": employee.name,
#         "age": employee.age,
#         "salary": employee.salary,
#         "department": employee.department 
#     }

# class User(BaseModel):
#     name: str
#     email: str
#     age: int

# @app.post("/user",response_model=User)
# def user(user: User):
#     return {
#         "name": user.name,
#         "age" : user.age,
#         "email": user.email,
#         "password" : 12345
#     }


# class Product(BaseModel):
#     name: str
#     price: float

# @app.post("/products",status_code=201,response_model=Product)
# def product(product:Product):
#     return product


# @app.get("/employee/{employee_id}")
# def get_employee(employee_id: int):

#     if employee_id != 1:
#         raise HTTPException(
#             status_code=404,
#             detail="Employee not found"
#         )

#     return {
#         "id": 1,
#         "name": "Ayush",
#         "salary": 50000
#     }



# employees = {
#     1: {
#         "id": 1,
#         "name": "Ayush",
#         "salary": 50000
#     },
#     2: {
#             "id": 2,
#             "name": "Ritik",
#             "salary": 50000
#         }
# }
# @app.get("/employee_list")
# def employee():
#     return list(employees.values())


# # class Employee(BaseModel):
# #     id: int
# #     name: str
# #     salary: float

# @app.post("/employee_list",status_code=201,response_model=list[Employee])
# def add_employee(employee:Employee):
#     employees[employee.id] = employee.model_dump()
#     return list(employees.values())


# @app.get("/employees/{employee_id}")
# def employeebyid(employee_id:int):
#     print("Received ID:", employee_id)
#     print("Employee dictionary:", employees)
#     print("Available keys:", list(employees.keys()))
#     print("ID exists:", employee_id in employees)
#     if employee_id not in employees:
#         raise HTTPException(status_code=404, detail="Employee not found")

#     return employees[employee_id]

# class EmployeeUpdate(BaseModel):
#     name: str
#     salary: float

# @app.put("/employees/{employee_id}")
# def employee_update(employee_id:int,employee:EmployeeUpdate):
#     if employee_id not in employees:
#         raise HTTPException(status_code=404,detail="Employee not found")

#     employees[employee_id]["name"]=employee.name
#     employees[employee_id]["salary"]=employee.salary

#     return {
#         "message": "Employee updated Successfully",
#         "employee": employees[employee_id]
#     }

# @app.delete("/employees/{employee_id}")
# def employee_update(employee_id:int):
#     if employee_id not in employees:
#         raise HTTPException(status_code=404,detail="Employee not found")

#     deleted_employee= employees.pop(employee_id)

#     return {
#         "message": "Employee deleted Successfully",
#         "employee": deleted_employee
#     }

test_connection()

# Base.metadata.create_all(bind=engine)


@app.post("/employee", status_code=201)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):

    department = db.query(Department).filter(
        Department.id == employee.department_id
    ).first()

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )
    new_employee = Employee(
        name=employee.name,
        department=department,
        salary=employee.salary
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return {
        "message": "Employee added successfully",
        "employee": {
            "id": new_employee.id,
            "name": new_employee.name,
            "department": new_employee.department,
            "salary": new_employee.salary
        }
    }


@app.get("/employee", response_model=list[EmployeeResponse])
def get_employee(db:Session= Depends(get_db)):
    employee= db.query(Employee).options(joinedload(Employee.department)).all()
    return employee

@app.get("/employee/{employee_id}",response_model=EmployeeResponse)
def search_employee(employee_id: int, db: Session=Depends(get_db)):
    employee= db.query(Employee).options(joinedload(Employee.department)).filter(Employee.id ==employee_id).first()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employee

@app.put("/employee/{employee_id}", response_model= EmployeeUpdate)
def update_employee(employee_id:int, employee_update:EmployeeUpdate,db:Session=Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not Found")

    employee.name= employee_update.name
    employee.department= employee_update.department
    employee.salary= employee_update.salary

    db.commit()
    db.refresh(employee)

    return employee



@app.delete("/employee/{employee_id}")
def delete_employee(employee_id:int,db:Session=Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not Found")

    db.delete(employee)
    db.commit()

    return {
        "message" : "Employee Deleted successfully",
        "employee" : employee_id
    }

@app.post("/department",response_model=DepartmentResponse, status_code=201)
def create_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db)
):

    existing_department = db.query(Department).filter(
        Department.name == department.name
    ).first()

    if existing_department:
        raise HTTPException(
            status_code=404,
            detail="Department is already Exist"
        )
    new_department = Department(
        name=department.name,
    )

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return {
        "message": "Department added successfully",
        "department": {
            "id": new_department.id,
            "name": new_department.name,
        }
    }

@app.get("/department/{department_id}",response_model=DepartmentwithEmployee)
def search_department(department_id: int, db: Session=Depends(get_db)):
    department= db.query(Department).options(joinedload(Department.employees)).filter(Department.id == department_id).first()

    if department is None:
        raise HTTPException(status_code=404, detail="Depeartment not found")

    return department

@app.patch("/department/{department_id}")
def patch_department(
    department_id: int,
    department_update: DepartmentPatch,
    db: Session = Depends(get_db)
):
    department = db.query(Department).filter(
        Department.id == department_id
    ).first()

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    update_data = department_update.model_dump(
        exclude_unset=True
    )

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    if "name" in update_data:
        existing = db.query(Department).filter(
            Department.name == update_data["name"],
            Department.id != department_id
        ).first()

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Department name already exists"
            )

    for key, value in update_data.items():
        setattr(department, key, value)

    db.commit()
    db.refresh(department)

    return department

from sqlalchemy.orm import joinedload

@app.get("/employees/filter", response_model=list[EmployeeResponse])
def filter_employees(
    department_id: int | None = None,
    min_salary: float | None = None,
    max_salary: float | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Employee).options(
        joinedload(Employee.department)
    )

    if department_id is not None:
        query = query.filter(
            Employee.department_id == department_id
        )

    if min_salary is not None:
        query = query.filter(
            Employee.salary >= min_salary
        )

    if max_salary is not None:
        query = query.filter(
            Employee.salary <= max_salary
        )

    return query.all()

@app.get("/employees/sort", response_model=list[EmployeeResponse])
def sort_employees(
    order: str = "asc",
    db: Session = Depends(get_db)
):
    query = db.query(Employee).options(
        joinedload(Employee.department)
    )

    if order == "asc":
        query = query.order_by(Employee.salary.asc())

    elif order == "desc":
        query = query.order_by(Employee.salary.desc())

    else:
        raise HTTPException(
            status_code=400,
            detail="Order must be asc or desc"
        )

    return query.all()

@app.get("/employees", response_model=list[EmployeeResponse])
def get_employees(
    page: int = 1,
    page_size: int = 5,
    db: Session = Depends(get_db)
):
    if page < 1 or page_size < 1:
        raise HTTPException(
            status_code=400,
            detail="Page and page_size must be positive"
        )

    offset_value = (page - 1) * page_size

    employees = (
        db.query(Employee)
        .options(joinedload(Employee.department))
        .order_by(Employee.id.asc())
        .offset(offset_value)
        .limit(page_size)
        .all()
    )

    return employees