from pydantic import BaseModel,Field,ConfigDict

class EmployeeCreate(BaseModel):
    name: str= Field(min_length=3)
    department: str
    salary: float = Field(gt=0)

class DepartmentResponse(BaseModel):
    id: int
    name: str

    model_config= ConfigDict(from_attributes = True)

class EmployeeResponse(BaseModel):
    id: int
    name: str
    salary: float
    department: DepartmentResponse

    model_config= ConfigDict(from_attributes = True)

class EmployeeUpdate(BaseModel):
    name: str= Field(min_length=3)
    department: str
    salary: float = Field(gt=0)