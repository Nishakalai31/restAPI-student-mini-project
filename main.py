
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

# Student Records
students = [
    Student(student_id=101, name="Arun", department="CSE", year=3, email="arun@gmail.com"),
    Student(student_id=102, name="Yathra", department="IT", year=2, email="yathra@gmail.com"),
    Student(student_id=103, name="Gopika", department="ECE", year=3, email="gopi@gmail.com")
]

# 1. GET API - Display all students
@app.get("/students")
def get_students():
    return students


# 2. POST API - Add a new student
@app.post("/students")
def add_student(student: Student):

    for s in students:
        if s.student_id == student.student_id:
            raise HTTPException(status_code=400, detail="Student already exists")

    students.append(student)

    return {
        "message": "Student added successfully",
        "student": student
    }


# 3. PUT API - Update student details
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, s in enumerate(students):
        if s.student_id == student_id:

            if updated_student.student_id != student_id:
                raise HTTPException(status_code=400, detail="Student ID cannot be changed")

            students[index] = updated_student

            return {
                "message": "Student updated successfully",
                "student": updated_student
            }

    raise HTTPException(status_code=404, detail="Student not found")


# 4. DELETE API - Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for s in students:
        if s.student_id == student_id:
            students.remove(s)

            return {
                "message": "Student deleted successfully",
                "student": s
            }

    raise HTTPException(status_code=404, detail="Student not found")
