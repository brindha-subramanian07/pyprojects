
from sqlalchemy.orm import Session

import models
import schemas


# CREATE STUDENT
def create_student(db: Session, student: schemas.StudentCreate):
    new_student = models.Student(**student.model_dump())

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# GET ALL STUDENTS
def get_students(db: Session):
    return db.query(models.Student).all()


# GET STUDENT BY ID
def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()


# UPDATE STUDENT
def update_student(
    db: Session,
    student_id: int,
    student_data: schemas.StudentUpdate
):
    student = get_student(db, student_id)

    if student is None:
        return None

    student.name = student_data.name
    student.age = student_data.age
    student.department = student_data.department

    db.commit()
    db.refresh(student)

    return student


# DELETE STUDENT
def delete_student(db: Session, student_id: int):
    student = get_student(db, student_id)

    if student is None:
        return None

    db.delete(student)
    db.commit()

    return student


# CREATE CHAT MESSAGE
def create_message(db: Session, message: schemas.MessageCreate):
    new_message = models.Message(**message.model_dump())

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    return new_message


# GET ALL CHAT MESSAGES
def get_messages(db: Session):
    return db.query(models.Message).all()
