
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from db import Base

class Department(Base):
    __tablename__="department"

    id = Column(Integer, primary_key=True, index= True)
    name =Column(String(100),nullable=False)

    employees= relationship("Employee",
                            back_populates="department" )

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    department_id = Column(Integer, ForeignKey("department.id"))
    salary = Column(Float)

    department= relationship("Department",
                             back_populates="employees")
