from pydantic import BaseModel,Field,ConfigDict

class EmployeeCreate(BaseModel):
    name: str= Field(min_length=3)
    department: str
    salary: float = Field(gt=0)

class EmployeeResponse(BaseModel):
    id: int
    name: str
    department: str
    salary: float

    model_config= ConfigDict(from_attributes = True)

class EmployeeUpdate(BaseModel):
    name: str= Field(min_length=3)
    department: str
    salary: float = Field(gt=0)