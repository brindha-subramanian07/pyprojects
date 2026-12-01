from fastapi import APIRouter
from models.schemas import StudentIn

router = APIRouter()

students = []


@router.post("/students")
def add_student(student: StudentIn):

    students.append(student.model_dump())

    return {
        "message": "Student added successfully",
        "student": student
    }


@router.get("/students")
def get_students():

    return students