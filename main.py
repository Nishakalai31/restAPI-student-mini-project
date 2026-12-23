
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Student Model
class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str

# Student Details (Outside the class)
students = [
    Student(
        student_id=101,
        name="Arun",
        department="CSE",
        year=3,
        email="arun@gmail.com"
    ),
    Student(
        student_id=102,
        name="Yathra",
        department="IT",
        year=2,
        email="yathra@gmail.com"
    ),
    Student(
        student_id=103,
        name="Gopika",
        department="ECE",
        year=3,
        email="gopi@gmail.com"
    )
]

# GET API
@app.get("/Student")
def get_details():
    return students

