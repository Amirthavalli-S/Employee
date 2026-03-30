from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import Base, engine, get_db
from models import Employees
from employees import EmployeesCreate, EmployeesResponse

app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"message": "Employee API working"}


#  CREATE
@app.post("/employees", response_model=EmployeesResponse)
def create_employee(
    employee: EmployeesCreate,
    db: Session = Depends(get_db)
):
    new_employee = Employees(**employee.model_dump())
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee


#  READ ALL
@app.get("/employees", response_model=List[EmployeesResponse])
def get_employees(db: Session = Depends(get_db)):
    return db.query(Employees).all()


#  READ BY ID
@app.get("/employees/{employee_id}", response_model=EmployeesResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(Employees).filter(
        Employees.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employee


#  UPDATE
@app.put("/employees/{employee_id}", response_model=EmployeesResponse)
def update_employee(
    employee_id: int,
    updated_data: EmployeesCreate,
    db: Session = Depends(get_db)
):
    employee = db.query(Employees).filter(
        Employees.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    employee.name = updated_data.name
    employee.age = updated_data.age
    employee.department = updated_data.department

    db.commit()
    db.refresh(employee)
    return employee


# DELETE
@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(Employees).filter(
        Employees.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete(employee)
    db.commit()

    return {"message": "Employee deleted successfully"}
