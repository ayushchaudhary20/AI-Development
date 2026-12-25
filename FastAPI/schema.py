from pydantic import BaseModel,Field,ConfigDict

class EmployeeCreate(BaseModel):
    name: str= Field(min_length=3)
    department_id: int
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

class DepartmentCreate(BaseModel):
    name: str= Field(min_length=3)

class DepartmentUpdate(BaseModel):
    name: str= Field(min_length=3)

class EmployeeBasicResponse(BaseModel):
    id: int
    name: str
    salary: float

    model_config = ConfigDict(from_attributes=True)

class DepartmentwithEmployee(BaseModel):
    id: int
    name: str
    employees: list[EmployeeBasicResponse]

    model_config= ConfigDict(from_attributes = True)

class DepartmentPatch(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2
    )